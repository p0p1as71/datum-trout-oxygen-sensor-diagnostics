"""Post-hoc descriptive audit of existing outputs; does not rerun simulations."""
from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
p=Path(sys.argv[1]); ev=json.loads((p/'evidence.json').read_text())
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
assert all(sha(p/(k+'.csv'))==v['csv_sha256'] for k,v in ev['tables'].items())
assert all(sha(p/'figures'/k)==v for k,v in ev['figures'].items())
a=pd.read_csv(p/'L02_scenarios.csv');d=a[a.n==40]; phys=d[d.physical];p20=a[a.n==20];
# Analytical check: uniform shares equal flow shares, no injection; both layers coincide with mass balance.
z=a[(a.bottom_share==.35)&(a.addition_equiv_mg_l==0)];expected=8-564*z.demand_mg_kg_h/(3600*10)
assert np.max(abs(z.minimum-expected))<1e-10
# Difference-only diagnostic, using exactly the already specified discrepancy criterion.
s=pd.read_csv(p/'L04_series.csv');rows=[]
for (k,j),g in s.groupby(['kind','rep']):
    g=g.sort_values('t');label=g.fault.to_numpy(dtype=bool);delta=(g.sensor_a-g.sensor_b).abs().gt(.3).to_numpy();alert=np.convolve(delta.astype(int),np.ones(4,dtype=int),'full')[:len(delta)]==4
    z=np.r_[False,alert,False].astype(int);segments=list(zip(np.flatnonzero(np.diff(z)==1),np.flatnonzero(np.diff(z)==-1)));hit=np.flatnonzero(label&alert);start=np.flatnonzero(label);rows.append(dict(kind=k,rep=j,episodes=int(label.any()),detected=int(len(hit)>0),delay_h=(hit[0]-start[0])/4 if len(hit) else np.nan,false_groups=sum(not label[x:y].any() for x,y in segments),clean_weeks=(~label).sum()/len(label)))
q=pd.DataFrame(rows).groupby('kind').agg(episodes=('episodes','sum'),detected=('detected','sum'),delay_h=('delay_h','mean'),false_groups=('false_groups','sum'),clean_weeks=('clean_weeks','sum')).reset_index();q['recall']=q.detected/q.episodes.replace(0,np.nan);q['false_per_clean_week']=q.false_groups/q.clean_weeks;q.to_csv(p/'L04_discrepancy_only_exploratory.csv',index=False,float_format='%.12g')
res={'input_hashes_checked':len(ev['tables']),'figure_hashes_checked':len(ev['figures']),'L02':{'scenarios':len(d),'physical_n40':len(phys),'max_mass_relative_residual':float(a.residual.max()),'max_n20_n40_delta':float(p20.delta_to_n40.max()),'n20_n40_below_0.1':int((p20.delta_to_n40<.1).sum()),'outlet_ge_5_min_lt_5':int(((phys.mixed_outlet>=5)&(phys.minimum<5)).sum()),'max_overestimate':float(phys.overestimate.max()),'analytic_uniform_check':True},'post_hoc_note':'Discrepancy-only ablation uses existing synthetic outputs and frozen threshold; not confirmatory. No new simulation.','derived_sha256':sha(p/'L04_discrepancy_only_exploratory.csv')}
(p/'audit_existing.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2));print(q.to_string(index=False))
