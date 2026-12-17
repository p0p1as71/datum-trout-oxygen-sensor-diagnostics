#!/usr/bin/env python3
"""Post-hoc paired counterfactual of synthetic faults, and 4 vs 5 identical values on LRO. Original results unchanged."""
import argparse,csv,hashlib,json,math,sqlite3
from pathlib import Path
from datetime import datetime,timedelta
import numpy as np
p=argparse.ArgumentParser();p.add_argument('synthetic',type=Path);p.add_argument('source_dir',type=Path);a=p.parse_args()
# Independently reimplement frozen generator; confirm every generated value against saved data.
N=672;rng=np.random.default_rng(2026121503); data={}
for r in csv.DictReader(a.synthetic.open()):data.setdefault((r['kind'],int(r['rep'])),[]).append(r)
assert len(data)==180

def alarms(x,z,flat_changes=4):
 one=np.zeros(len(x),bool); disc=np.zeros(len(x),bool);flat=0; streak=0
 for i,v in enumerate(x):
  delta=abs(v-x[i-1]) if i else 0.
  flat=flat+1 if delta==0 else 0
  streak=streak+1 if abs(v-z[i])>.3 else 0
  one[i]=(delta>.6 or flat>=flat_changes or not np.isfinite(v));disc[i]=streak>=4
 return one,one|disc,disc
counter=[];max_error=0
for kind in ('clean','drift','spike','stuck','missing','common_drift'):
 for rep in range(30):
  t=np.arange(N);y=8.5+.35*np.sin(2*np.pi*t/96-.8);noise=np.zeros(N)
  for i in range(1,N):noise[i]=.8*noise[i-1]+rng.normal(0,.05)
  y+=noise
  for d in range(7):
   onset=d*96+int(rng.integers(16,56));amp=rng.uniform(2.2,3.2);duration=16 if rep%2==0 else 1
   for i in range(duration+16):
    j=onset+i
    if j>=N:break
    y[j]-=amp*((i+1)/duration if i<duration else 1-(i-duration+1)/16)
  x0=y+rng.normal(0,.04,N);z0=y+rng.normal(0,.04,N);x=x0.copy();z=z0.copy();sign=rng.choice((-1,1));label=np.zeros(N,bool);start=192;end=480
  if kind in ('drift','common_drift'):
   drift=sign*np.linspace(0,.5,end-start);x[start:end]+=drift;label[start:end]=True
   if kind=='common_drift':z[start:end]+=drift
  elif kind=='spike':end=start+4;x[start:end]+=sign*1.2;label[start:end]=True
  elif kind=='stuck':end=start+32;x[start:end]=x[start-1];label[start:end]=True
  elif kind=='missing':end=start+32;x[start:end]=np.nan;label[start:end]=True
  rr=data[(kind,rep)];assert len(rr)==N
  for key,v in [('true_od',y),('sensor_a',x),('sensor_b',z)]:
   saved=np.array([float(r[key]) if r[key] else np.nan for r in rr]);assert np.allclose(v,saved,rtol=0,atol=1e-9,equal_nan=True);max_error=max(max_error,float(np.nanmax(abs(v-saved))))
  assert np.array_equal(label,[r['fault']=='True' for r in rr]);actual=alarms(x,z);baseline=alarms(x0,z0)
  for j,method in enumerate(('single','redundant','discrepancy_only')):
   if j<2:assert np.array_equal(actual[j],[r[method+'_alert']=='True' for r in rr])
   counter.append(dict(kind=kind,method=method,episode=int(label.any()),original_overlap=int((actual[j]&label).any()),baseline_overlap=int((baseline[j]&label).any()),new_alert_point_overlap=int((actual[j]&~baseline[j]&label).any()),episode_only_if_none_in_baseline=int((actual[j]&label).any() and not (baseline[j]&label).any())))
with sqlite3.connect(':memory:') as con:
 con.execute('create table c(kind text,method text,episode int,original_overlap int,baseline_overlap int,new_alert_point_overlap int,episode_only_if_none_in_baseline int)');keys=list(counter[0]);con.executemany('insert into c values (?,?,?,?,?,?,?)',[tuple(r[k] for k in keys) for r in counter]);q=con.execute('select kind,method,sum(episode),sum(original_overlap),sum(baseline_overlap),sum(new_alert_point_overlap),sum(episode_only_if_none_in_baseline) from c group by kind,method');out=[dict(zip(keys,r)) for r in q.fetchall()]
# Four equal readings (3 transitions) as literally phrased in E01 vs 5 in actual code.
real=[]
for name in ('MainStreet2017.csv','FranklinBasin2017.csv','Mendon2017.csv'):
 rows=list(csv.DictReader((a.source_dir/name).open()));t=[datetime.fromisoformat(r['datetime']) for r in rows]
 def num(v):
  try:return float(v)
  except ValueError:return math.nan
 raw=[num(r['do']) for r in rows];lab=[bool(r['do_qual'].strip()) and r['do_qual'].strip().lower() not in ('nan','null') for r in rows];cor=[num(r['do_cor']) for r in rows];eligible=[l or (math.isfinite(c) and c>=0) for l,c in zip(lab,cor)]
 adj=[False]+[v-u==timedelta(minutes=15) for u,v in zip(t,t[1:])]
 def grouping(mask):
  result=[]
  for i,b in enumerate(mask):
   if b:
    if result and result[-1][-1]==i-1 and adj[i]:result[-1].append(i)
    else:result.append([i])
  return result
 for k in (3,4):
  count=0;alarm=[]
  for i,v in enumerate(raw):
   valid=math.isfinite(v) and v>=0;prevvalid=i>0 and math.isfinite(raw[i-1]) and raw[i-1]>=0;delta=abs(v-raw[i-1]) if valid and prevvalid and adj[i] else math.nan
   count=count+1 if delta==0 else 0
   alarm.append(eligible[i] and (not valid or delta>.6 or count>=k))
  ep=grouping([l and e for l,e in zip(lab,eligible)]);groups=grouping(alarm);real.append(dict(site=name,identical_values=k+1,episodes=len(ep),detected=sum(any(alarm[i] for i in g) for g in ep),unmatched_groups=sum(not any(lab[i] for i in g) for g in groups),tp=sum(l and b for l,b in zip(lab,alarm)),fp=sum(not l and b for l,b in zip(lab,alarm)),observed_rows=len(rows)))
assert sum(r['detected'] for r in real if r['identical_values']==5)==4 and sum(r['unmatched_groups'] for r in real if r['identical_values']==5)==846
print(json.dumps(dict(audit='PASS',scope='post-hoc counterfactual and literal protocol sensitivity, no threshold selection',synthetic_rows=sum(map(len,data.values())),max_regeneration_error=max_error,synthetic_sha256=hashlib.sha256(a.synthetic.read_bytes()).hexdigest(),counterfactual=out,real_rule_sensitivity=real,numpy=np.__version__,sqlite=sqlite3.sqlite_version),indent=2))
