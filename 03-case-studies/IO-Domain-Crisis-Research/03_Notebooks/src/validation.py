"""Validate schema/provenance and expose unresolved parameters without imputation."""
from pathlib import Path
import csv, math, hashlib
ROOT=Path(__file__).resolve().parents[2]
def read(name):
    with (ROOT/'01_Evidence'/'data'/name).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
def audit():
    evidence={r['evidence_id']:r for r in read('evidence_register.csv')}
    out=[]
    for r in read('risk_inputs.csv'):
        flags=[]
        ids=set(r['evidence_ids'].split(';'))
        if ids-set(evidence): flags.append('broken evidence reference')
        if not any(evidence.get(i,{}).get('review_status')=='VERIFIED' for i in ids): flags.append('no independently verified external claim')
        if r.get('parameter_basis')!='DIRECT_PARAMETER_EVIDENCE': flags.append('no direct parameter evidence')
        if not r.get('approval_ref','').strip(): flags.append('missing approval reference')
        for keys, is_p in [(('low','mode','high'),r['kind']!='recurring'),(('loss_low','loss_mode','loss_high'),False)]:
            vals=[r[k] for k in keys]
            if not all(vals): flags.append('missing '+keys[0]); continue
            try:
                a,b,c=map(float,vals)
                if not all(map(math.isfinite,(a,b,c))) or not 0<=a<=b<=c or (is_p and c>1): flags.append('invalid bounds '+keys[0]); continue
                if a==0 or c/a<{'A':2,'B':3,'C':5,'D':10}[r['parameter_grade']]: flags.append('review width '+keys[0])
            except ValueError: flags.append('invalid numeric value')
        if r['status']!='VERIFIED': flags.append('not approved for formal analysis')
        out.append({'risk_id':r['risk_id'],'status':'BLOCKED' if flags else 'READY','findings':'; '.join(flags)})
    return out
if __name__=='__main__':
    results=audit()
    with (ROOT/'04_Results'/'validation_report.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['risk_id','status','findings']);w.writeheader();w.writerows(results)
    for r in results: print(r)
    print('Ready:',sum(r['status']=='READY' for r in results),'of',len(results))
