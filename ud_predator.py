# Read-only Universal Decomposition on existing predator-stage tanks.
# Source: /workspace/forward-combined-run/data/runs/PRED.pkl (not modified). Output: ud_predator.csv here.
# R(I) = R(A+B) - R(A) - R(B) + R(BASE_L), computed per paired tank, 95% CI = mean +/- 1.96 SD/sqrt(n).
import pickle, sys, numpy as np, pandas as pd
d=pickle.load(open('/workspace/forward-combined-run/data/runs/PRED.pkl','rb'))
df=pd.DataFrame(d['rows'])
df['overt_any']=(df.overt>0).astype(float)
df['eliminated']=((df.overt==0)&(df.dorm_alive==0)&(df.sponge_alive==0)).astype(float)
df['n_dormant']=df.dorm_alive.astype(float)
key=['cancer','k','sponge']
W={a:g.set_index(key).sort_index() for a,g in df.groupby('arm')}
combos=[('PRED_SSTAR','PRED','SSTAR_L'),('PRED_CARPET_GL','PRED','CARPET_GLOBAL'),('PRED_CARPET_SEL','PRED','CARPET_SELECT'),('PRED_DECOY','PRED','DECOY'),('ALARM_CARPET','ALARM','CARPET_GLOBAL')]
out=[]
for ab,a,b in combos:
    for oc in ['overt_any','eliminated','n_dormant']:
        base=W['BASE_L'][oc]; A=W[a][oc]-base; B=W[b][oc]-base; AB=W[ab][oc]-base
        RI=AB-A-B; n=len(RI)
        m=RI.mean(); se=RI.std(ddof=1)/np.sqrt(n)
        chk=abs(AB.mean()-(A.mean()+B.mean()+m))
        sc=100 if oc!='n_dormant' else 1
        out.append(dict(combo=ab,partA=a,partB=b,outcome=oc,n=n,whole=AB.mean()*sc,R_A=A.mean()*sc,R_B=B.mean()*sc,R_I=m*sc,lo=(m-1.96*se)*sc,hi=(m+1.96*se)*sc,check_absdiff=chk,check_ok=chk<1e-9))
o=pd.DataFrame(out); o.to_csv('ud_predator.csv',index=False); print(o.round(3).to_string())
