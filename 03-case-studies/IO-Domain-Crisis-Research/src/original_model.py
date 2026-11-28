#!/usr/bin/env python3
"""
CP5408 A2 - .io domain risk scoring model (reproducible).
Run:  python3 score_model.py          (stdlib + numpy only)
Seed fixed -> identical output on every run.
Units: P = probability over horizon H (5 y); I = single-event loss, % of ARR;
       E = P x I = expected loss over H, % of ARR.
"""
import numpy as np

SEED, N = 20261129, 100_000
rng = np.random.default_rng(SEED)

def tri(lo, mode, hi, n=None):
    return rng.triangular(lo, mode, hi, n if n else N)

# ---------- 1. Band tables (Section 3 of the standard) ----------
L_BANDS = [("L1", 0.00, 0.01, 0.005), ("L2", 0.01, 0.05, 0.022), ("L3", 0.05, 0.20, 0.10),
           ("L4", 0.20, 0.50, 0.316), ("L5", 0.50, 1.00, 0.70)]
I_BANDS = [("I1", 0.0, 0.1, 0.05), ("I2", 0.1, 0.5, 0.22), ("I3", 0.5, 2.0, 1.0),
           ("I4", 2.0, 8.0, 4.0), ("I5", 8.0, 100.0, 15.0)]
E_RATING = [(0.05, "Low"), (0.25, "Moderate"), (1.0, "High"), (1e9, "Critical")]

def band(x, table):
    for name, lo, hi, _ in table:
        if x < hi: return name
    return table[-1][0]
def rating(e):
    for thr, name in E_RATING:
        if e < thr: return name

# ---------- 2. Evidence-credit rule (Section 3.7) ----------
CF_EVIDENCE = {"A": 1.0, "B": 0.8, "C": 0.5, "D": 0.25}
CF_VERIFY   = {"exercised": 1.0, "implemented": 0.5, "planned": 0.2}
FLOOR = 0.10   # no control may claim more than a 90 % reduction
def credited(m_claimed, cf):
    """benefits (m<1) are discounted & floored; harms (m>1) applied in full."""
    if m_claimed >= 1.0: return m_claimed
    return max(FLOOR, 1.0 - cf * (1.0 - m_claimed))

# ---------- 3. Baseline inputs: (min, mode, max) ----------
INP = {
 "R1a_A": (0.25, 0.45, 0.70), "R1a_B": (0.25, 0.50, 0.75), "R1a_C": (0.30, 0.60, 0.85),
 "R1a_I": (0.3, 1.0, 3.0),
 "R1b_P": (0.0005, 0.003, 0.01), "R1b_I": (8, 15, 40),
 "R2_P": (0.04, 0.15, 0.40),  "R2_I": (0.2, 1.5, 6.0),
 "R3_P": (0.03, 0.12, 0.40),  "R3_I": (0.1, 0.6, 3.0),
 "R4_P": (0.01, 0.05, 0.15),  "R4_I": (2.0, 7.0, 20.0),
 "R5_Pd": (0.05, 0.20, 0.50), "R5_I": (0.3, 1.5, 6.0),
 "R6_P": (0.05, 0.20, 0.50),  "R6_I": (0.2, 1.0, 4.0),
 "R7_P": (0.06, 0.35, 0.60),  "R7_I": (0.05, 0.15, 0.5),
}
def draw(k): return tri(*INP[k])
def mode(k):  return INP[k][1]

# ---------- 4. Strategy modifiers (claimed multipliers, basis, credit) ----------
# (risk, 'P' or 'I', claimed m, credit factor)
K1_MFA = 1 - 0.9922      # Meyer et al. 2023 (Microsoft): MFA cuts compromise risk by 99.22 %
STRAT = {
 "A": dict(mig="trigger",
           mods={}),
 "B": dict(mig="certain",
           mods={("R1a","I"):(0.05,CF_VERIFY["exercised"]), ("R1b","I"):(0.02,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.05,CF_VERIFY["exercised"]),  ("R3","P"):(0.5,CF_EVIDENCE["D"]),
                 ("R5","Pd"):(1.5,1.0), ("R6","P"):(1.5,1.0)}),
 "C": dict(mig="certain",
           mods={("R1a","I"):(0.10,CF_VERIFY["exercised"]), ("R1b","I"):(0.10,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.15,CF_VERIFY["exercised"]),  ("R5","Pd"):(0.7,CF_EVIDENCE["D"]),
                 ("R4","P"):(1.5,1.0), ("R6","P"):(1.5,1.0)}),
 "D": dict(mig="trigger_or_R2",
           mods={("R1a","I"):(0.30,CF_VERIFY["exercised"]), ("R1b","I"):(0.30,CF_VERIFY["exercised"]),
                 ("R2","I"):(0.30,CF_VERIFY["exercised"]),  ("R4","P"):(1.2,1.0)}),
}
def mult(strat, risk, kind, verify_scale=1.0):
    m = STRAT[strat]["mods"].get((risk, kind))
    if m is None: return 1.0
    claimed, cf = m
    return credited(claimed, cf * verify_scale)

def run(strat=None, hardening=True, credit_scale=1.0, mfa_claim=K1_MFA, n=N):
    """Return dict risk -> E samples (% ARR over H). strat None = inherent baseline.
    The RNG is re-seeded on every call, so all strategies use IDENTICAL random draws
    (common random numbers) and can be compared pairwise."""
    global rng
    rng = np.random.default_rng(SEED)
    s = strat or "A"
    f = (lambda r, k: mult(s, r, k, credit_scale)) if strat else (lambda r, k: 1.0)
    P1a = draw("R1a_A") * draw("R1a_B") * draw("R1a_C")
    P2  = draw("R2_P") * f("R2","P")
    out = {}
    out["R1a"] = P1a * draw("R1a_I") * f("R1a","I")
    out["R1b"] = draw("R1b_P") * draw("R1b_I") * f("R1b","I")
    out["R2"]  = P2 * draw("R2_I") * f("R2","I")
    out["R3"]  = draw("R3_P") * f("R3","P") * draw("R3_I")
    k1 = credited(mfa_claim, CF_EVIDENCE["B"] * credit_scale) if (strat and hardening) else 1.0
    out["R4"]  = draw("R4_P") * f("R4","P") * k1 * draw("R4_I")
    mig = {"trigger": P1a, "certain": np.ones(N),
           "trigger_or_R2": P1a + P2 - P1a * P2}[STRAT[s]["mig"]]
    out["R5"]  = mig * draw("R5_Pd") * f("R5","Pd") * draw("R5_I")
    out["R6"]  = draw("R6_P") * f("R6","P") * draw("R6_I")
    out["R7"]  = draw("R7_P") * draw("R7_I")
    return out

def summarize(d):
    rows = {}
    for r, e in d.items():
        rows[r] = (np.median(e), np.percentile(e, 10), np.percentile(e, 90), np.mean(e))
    return rows

def card():
    """Deterministic scoring card (mode values) for baseline."""
    p1a = INP["R1a_A"][1] * INP["R1a_B"][1] * INP["R1a_C"][1]
    P = {"R1a": p1a, "R1b": mode("R1b_P"), "R2": mode("R2_P"), "R3": mode("R3_P"),
         "R4": mode("R4_P"), "R5": mode("R5_Pd") * p1a, "R6": mode("R6_P"), "R7": mode("R7_P")}
    I = {"R1a": mode("R1a_I"), "R1b": mode("R1b_I"), "R2": mode("R2_I"), "R3": mode("R3_I"),
         "R4": mode("R4_I"), "R5": mode("R5_I"), "R6": mode("R6_I"), "R7": mode("R7_I")}
    return P, I

if __name__ == "__main__":
    P, I = card()
    print("== Baseline scoring card (mode values; inherent, no controls) ==")
    print(f"{'ID':4} {'P(5y)':>7} {'L':>3} {'I(%ARR)':>8} {'I':>3} {'E=PxI':>8}  Rating  (band-midpoint E)")
    for r in P:
        lb, ib = band(P[r], L_BANDS), band(I[r], I_BANDS)
        lm = [x[3] for x in L_BANDS if x[0]==lb][0]; im = [x[3] for x in I_BANDS if x[0]==ib][0]
        e = P[r]*I[r]; eb = lm*im
        tail = " [tail rule->>=Moderate]" if ib=="I5" else ""
        print(f"{r:4} {P[r]:7.4f} {lb:>3} {I[r]:8.2f} {ib:>3} {e:8.4f}  {rating(e):8} (band E={eb:.4f}, {rating(eb)}){tail}")
    print("\n== Monte-Carlo (N=%d, seed=%d): E %%ARR over 5y, median [P10-P90] ==" % (N, SEED))
    base = summarize(run(None))
    for r,(m,lo,hi,mean) in base.items():
        print(f"{r:4} {m:8.4f} [{lo:8.4f}-{hi:8.4f}]  {rating(m)}")
    tot = sum(run(None).values())
    print(f"TOTAL baseline: median {np.median(tot):.3f}  P10-P90 [{np.percentile(tot,10):.3f}-{np.percentile(tot,90):.3f}]  mean {tot.mean():.3f}")
    print("\n== Strategy comparison (K1 hardening applied to all; mean/median total E, %ARR over 5y) ==")
    for scale, label in [(1.0, "credit as specified"), (0.5, "credit halved")]:
        print(f"-- {label}")
        res = {}
        for s in "ABCD":
            t = sum(run(s, credit_scale=scale).values()); res[s] = t
            print(f"  {s}: median {np.median(t):6.3f}  P10-P90 [{np.percentile(t,10):6.3f}-{np.percentile(t,90):6.3f}]  mean {t.mean():6.3f}")
    print("\n-- risk reduction vs inherent baseline (median totals)")
    b = np.median(sum(run(None).values()))
    for s_ in "ABCD":
        print(f"   {s_}: {100*(b-np.median(sum(run(s_).values())))/b:5.1f} %")
    print("\n-- paired comparison (common random numbers): P(row has lower total E than col)")
    T = {s_: sum(run(s_).values()) for s_ in "ABCD"}
    for a in "ABCD":
        print("  ", a, {b: round(float(np.mean(T[a] < T[b])), 3) for b in "ABCD" if b != a})
    T5 = {s_: sum(run(s_, credit_scale=0.5).values()) for s_ in "ABCD"}
    print("   credit halved: P(D<A)=%.3f P(D<C)=%.3f P(C<A)=%.3f P(B<A)=%.3f" % (
        np.mean(T5["D"]<T5["A"]), np.mean(T5["D"]<T5["C"]), np.mean(T5["C"]<T5["A"]), np.mean(T5["B"]<T5["A"])))
    print("\n-- per-risk medians by strategy (credit as specified)")
    for s in "ABCD":
        d = summarize(run(s))
        print(s, {r: round(float(v[0]),3) for r,v in d.items()})
    print("\n-- sensitivity: MFA claim 0.50 instead of 0.9922 (R4 only)")
    for s in "ABCD":
        t = sum(run(s, mfa_claim=0.5).values()); print(f"  {s}: median {np.median(t):.3f} mean {t.mean():.3f}")

    print("\n== Range-width rule check (final P and I, max/min ratio vs grade minimum) ==")
    MINR = {"A": 2, "B": 3, "C": 5, "D": 10}
    chk = {"R1a P": (0.25*0.25*0.30, 0.70*0.75*0.85, "D"), "R1a I": (*INP["R1a_I"][::2], "D"),
           "R1b P": (INP["R1b_P"][0], INP["R1b_P"][2], "B"), "R1b I": (INP["R1b_I"][0], INP["R1b_I"][2], "C"),
           "R2 P": (INP["R2_P"][0], INP["R2_P"][2], "D"), "R3 P": (INP["R3_P"][0], INP["R3_P"][2], "D"),
           "R4 P": (INP["R4_P"][0], INP["R4_P"][2], "D"), "R5 Pd": (INP["R5_Pd"][0], INP["R5_Pd"][2], "D"),
           "R6 P": (INP["R6_P"][0], INP["R6_P"][2], "D"), "R7 P": (INP["R7_P"][0], INP["R7_P"][2], "D")}
    for k, (lo, hi, g) in chk.items():
        print(f"   {k:7} ratio {hi/lo:6.1f}  grade {g} (min {MINR[g]})  {'OK' if hi/lo >= MINR[g] else 'FAIL'}")
