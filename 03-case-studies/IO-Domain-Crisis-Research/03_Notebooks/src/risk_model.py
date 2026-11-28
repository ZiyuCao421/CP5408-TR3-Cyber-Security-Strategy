"""Proposed calculation primitives; no corrected estimates until inputs approved."""
import math

def probability(p):
    if not math.isfinite(p) or not 0 <= p <= 1: raise ValueError('invalid probability')
    return p

def nonnegative(x):
    if not math.isfinite(x) or x < 0: raise ValueError('invalid nonnegative value')
    return x

def one_off(p, loss): return probability(p)*nonnegative(loss)
def recurring(h, rate, loss): return nonnegative(h)*nonnegative(rate)*nonnegative(loss)
def conditional(p_trigger,p_given,loss): return probability(p_trigger)*one_off(p_given,loss)
def credit(m, grade, state):
    nonnegative(m)
    cf=min({'A':1,'B':.8,'C':.5,'D':.25}[grade],{'planned':.2,'implemented':.5,'exercised':1}[state])
    return m if m>=1 else max(.1,1-cf*(1-m))
def rating(e, critical_impact=False):
    nonnegative(e)
    i=0 if e<.05 else 1 if e<.25 else 2 if e<1 else 3
    return ['Low','Moderate','High','Critical'][max(i,int(critical_impact))]
def gate(statuses):
    if not statuses or any(s not in {'PASS','FAIL','UNKNOWN'} for s in statuses): raise ValueError('invalid gate states')
    return 'FAIL' if 'FAIL' in statuses else 'UNKNOWN' if 'UNKNOWN' in statuses else 'PASS'
