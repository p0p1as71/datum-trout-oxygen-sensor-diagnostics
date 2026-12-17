#!/usr/bin/env python3
"""Independent standard-library check of L04-E02 aggregate metrics."""
import argparse,csv,hashlib,json,math
from pathlib import Path
from datetime import datetime,timedelta
from collections import defaultdict
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(a,b):
    if b=="": assert a is None,(a,b)
    else: assert a is not None and math.isclose(a,float(b),rel_tol=1e-10,abs_tol=1e-10),(a,b)
def parse(s):
    try:return float(s)
    except ValueError:return math.nan
def valid(v):return math.isfinite(v) and v>=0
def run(path):
    groups=defaultdict(list); rows=0; last=None; prev=math.nan; streak=0
    data=[]
    with path.open(newline="") as f:
        for r in csv.DictReader(f):
            t=datetime.fromisoformat(r["datetime"]);x=parse(r["do"]);cor=parse(r["do_cor"])
            label=r["do_qual"].strip().upper() not in ("","NULL","NAN")
            eligible=label or valid(cor)
            adj=(last is not None and t-last==timedelta(minutes=15))
            pair=adj and valid(x) and valid(prev)
            streak=streak+1 if pair and x==prev else 0
            jump=pair and abs(x-prev)>0.6
            flat=streak>=4
            missing=not valid(x)
            data.append((t,label,eligible,{"jump":jump,"flat":flat,"missing_invalid":missing,"combined":jump or flat or missing}))
            last=t;prev=x;rows+=1
    out=[]
    for method in ("jump","flat","missing_invalid","combined"):
        tp=fp=fn=tn=0; ep=[]; al=[]; ev=None; ag=None; prevtime=None
        for t,y,ok,alarms in data:
            a=alarms[method]
            adj=prevtime is not None and t-prevtime==timedelta(minutes=15)
            if ev is not None and (not adj or not (ok and y)):ep.append(ev);ev=None
            if ag is not None and (not adj or not (ok and a)):al.append(ag);ag=None
            if ok:
                if y and a:tp+=1
                elif a:fp+=1
                elif y:fn+=1
                else:tn+=1
                if y:
                    if ev is None:ev=[t,None]
                    if a and ev[1] is None:ev[1]=(t-ev[0]).total_seconds()/3600
                if a:
                    if ag is None:ag=[False]
                    ag[0]|=y
            prevtime=t
        if ev is not None:ep.append(ev)
        if ag is not None:al.append(ag)
        lead=[e[1] for e in ep if e[1] is not None]
        out.append((method,dict(tp=tp,fp=fp,fn=fn,tn=tn,episodes=len(ep),detected=len(lead),alert_groups=len(al),false_alarm_groups=sum(not x[0] for x in al),exposure_weeks=(tp+fp+fn+tn)/672,detected_delay_sum_h=sum(lead))))
    return out,rows
def main():
    p=argparse.ArgumentParser();p.add_argument("sources",type=Path);p.add_argument("results",type=Path)
    a=p.parse_args();e=json.loads((a.results/"evidence.json").read_text())
    for name,v in e["inputs"].items():
        assert sha(a.sources/name)==v["sha256"]
    for name,v in e["outputs"].items():assert sha(a.results/name)==v["sha256"]
    expected={}
    with (a.results/"metrics.csv").open(newline="") as f:
        for r in csv.DictReader(f):expected[(r["site"],r["method"])]=r
    pooled=defaultdict(lambda:defaultdict(float));count=0;rows=0
    def verify(site,method,m):
        r=expected[(site,method)]
        for k,v in m.items():compare(v,r[k])
        tp,fp,fn=m["tp"],m["fp"],m["fn"]
        ratio=lambda x,y:x/y if y else None
        for k,v in dict(precision=ratio(tp,tp+fp),recall=ratio(tp,tp+fn),f1=ratio(2*tp,2*tp+fp+fn),event_recall=ratio(m["detected"],m["episodes"]),false_groups_per_week=ratio(m["false_alarm_groups"],m["exposure_weeks"]),mean_detection_delay_h=ratio(m["detected_delay_sum_h"],m["detected"])).items():compare(v,r[k])
    for name in e["inputs"]:
        if not name.endswith("2017.csv"):continue
        site=name.removesuffix("2017.csv");metrics,n=run(a.sources/name);rows+=n
        for method,m in metrics:
            verify(site,method,m);count+=1
            for k,v in m.items():pooled[method][k]+=v
    for method,m in pooled.items():verify("POOLED",method,m);count+=1
    assert count==len(expected)
    print(json.dumps({"audit":"PASS","independent_implementation":"stdlib csv/datetime/state machine; no numpy/pandas; no source mutations","records":rows,"aggregate_metric_rows":count,"input_sha256":len(e["inputs"]),"output_sha256":len(e["outputs"]),"scope":"Integrity; all point and episode metrics, rates and delays; not independent clinical/fault truth."},indent=2))
if __name__=="__main__":main()
