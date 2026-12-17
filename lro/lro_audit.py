#!/usr/bin/env python3
"""L04-E02: fixed causal single-sensor rules versus technician qualifiers.
Read-only sources. Outputs aggregate metrics and an evidence manifest in NEW directory.
No packages installed, no downloads, no operational control.
"""
import argparse, hashlib, json, platform, tempfile
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd

COMMIT="1260f16ae254abadcd43d71ee1705c3eea1ea2d4"
FILES={
    "MainStreet2017.csv":"3ae403ae56387e5c3be5e240bb96a58b96d14f71",
    "FranklinBasin2017.csv":"98c94af84495060ae4e84a81344f31f88c9dd004",
    "Mendon2017.csv":"c2c0eebd98e746d3d96703ece0a0121f5c7de63c",
    "MainStreet_do_calib_dates.csv":"659a7171bf4459a4c78e3a4f6659041d49c14e0d",
}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def blob(p):
    b=Path(p).read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def ratio(a,b): return float(a/b) if b else None
def groups(mask,adj):
    mask=np.asarray(mask,dtype=bool); adj=np.asarray(adj,dtype=bool)
    start=np.flatnonzero(mask & ~(np.r_[False,mask[:-1]] & adj))
    end=np.flatnonzero(mask & ~(np.r_[mask[1:],False] & np.r_[adj[1:],False]))+1
    assert len(start)==len(end)
    return list(zip(start,end))
def rules(raw,adj):
    valid=np.isfinite(raw)&(raw>=0)
    prior=np.r_[np.nan,raw[:-1]]
    pair=adj&valid&np.r_[False,valid[:-1]]
    delta=np.where(pair,np.abs(raw-prior),np.nan)
    jump=delta>.6
    identical=np.equal(delta,0)
    flat=pd.Series(identical).rolling(4,min_periods=4).sum().eq(4).to_numpy()
    missing=~valid
    return {"jump":jump,"flat":flat,"missing_invalid":missing,
            "combined":jump|flat|missing}
def metrics(label,eligible,alert,adj):
    y=label&eligible; a=alert&eligible
    tp=int((y&a).sum()); fp=int((~y&a&eligible).sum())
    fn=int((y&~a).sum()); tn=int((~y&~a&eligible).sum())
    ep=groups(y,adj); al=groups(a,adj)
    leads=[int(np.flatnonzero(a[x:z])[0])*0.25 for x,z in ep if a[x:z].any()]
    fgroup=sum(not y[x:z].any() for x,z in al)
    assert tp+fp+fn+tn==int(eligible.sum())
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=ratio(tp,tp+fp),recall=ratio(tp,tp+fn),
        f1=ratio(2*tp,2*tp+fp+fn),episodes=len(ep),detected=len(leads),event_recall=ratio(len(leads),len(ep)),
        alert_groups=len(al),false_alarm_groups=fgroup,exposure_weeks=float(eligible.sum()/672),
        false_groups_per_week=ratio(fgroup,eligible.sum()/672),detected_delay_sum_h=float(sum(leads)),
        mean_detection_delay_h=ratio(sum(leads),len(leads)))
def read(p):
    d=pd.read_csv(p)
    assert {"datetime","do","do_cor","do_qual"}.issubset(d)
    t=pd.to_datetime(d.datetime,errors="raise")
    assert t.notna().all() and t.is_unique and t.is_monotonic_increasing
    assert (t.dt.floor("15min")==t).all()
    adj=t.diff().eq(pd.Timedelta(minutes=15)).to_numpy()
    raw=pd.to_numeric(d.do,errors="raise").to_numpy(float)
    cor=pd.to_numeric(d.do_cor,errors="raise").to_numpy(float)
    label=d.do_qual.notna().to_numpy()
    eligible=label|(np.isfinite(cor)&(cor>=0))
    return d,t,adj,raw,cor,label,eligible
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",required=True,type=Path);p.add_argument("--output-root",required=True,type=Path)
    a=p.parse_args()
    protocol=Path(__file__).with_name("PROTOCOL_L04_E02_ES_EN.md")
    inputs={}
    for name,expected in FILES.items():
        f=a.source_dir/name
        if blob(f)!=expected: raise ValueError(f"{name}: source Git blob mismatch")
        inputs[name]={"git_blob":expected,"sha256":sha(f),"bytes":f.stat().st_size,
                      "url":f"https://raw.githubusercontent.com/AmberSJones/PyHydroQC/{COMMIT}/LRO_data/{name}"}
    assert groups([True,True,True,False,True],[False,True,False,True,True])==[(0,2),(2,3),(4,5)]
    test=rules(np.array([1.,1.,1.,1.,1.,2.,np.nan,2.]),np.array([False,True,True,True,True,True,True,True]))
    assert np.flatnonzero(test["flat"]).tolist()==[4] and np.flatnonzero(test["jump"]).tolist()==[5]
    assert np.flatnonzero(test["missing_invalid"]).tolist()==[6]
    records=[]; qc=[]; drift=[]; all_site={}
    for name in FILES:
        if not name.endswith("2017.csv"):continue
        d,t,adj,raw,cor,label,eligible=read(a.source_dir/name)
        alerts=rules(raw,adj)
        site=name.removesuffix("2017.csv")
        all_site[site]=(t,alerts,eligible,label)
        qc.append(dict(site=site,rows=len(d),start=str(t.iloc[0]),end=str(t.iloc[-1]),
                       missing_grid_slots=int((t.iloc[-1]-t.iloc[0])/pd.Timedelta(minutes=15))+1-len(d),
                       valid_raw=int((np.isfinite(raw)&(raw>=0)).sum()),
                       corrected_valid=int((np.isfinite(cor)&(cor>=0)).sum()),
                       corrected_invalid=int((~np.isfinite(cor)|(cor<0)).sum()),
                       qualified=int(label.sum()),eligible=int(eligible.sum()),unassessable=int((~eligible).sum()),
                       qualifier_counts=json.dumps({str(k):int(v) for k,v in d.do_qual.value_counts().items()})))
        for method,alert in alerts.items():
            records.append(dict(site=site,method=method,**metrics(label,eligible,alert,adj)))
    frame=pd.DataFrame(records)
    for method,g in frame.groupby("method",sort=True):
        sums=g[["tp","fp","fn","tn","episodes","detected","alert_groups","false_alarm_groups",
                "exposure_weeks","detected_delay_sum_h"]].sum().to_dict()
        for k in ("tp","fp","fn","tn","episodes","detected","alert_groups","false_alarm_groups"): sums[k]=int(sums[k])
        tp,fp,fn=sums["tp"],sums["fp"],sums["fn"]
        sums.update(precision=ratio(tp,tp+fp),recall=ratio(tp,tp+fn),f1=ratio(2*tp,2*tp+fp+fn),
                    event_recall=ratio(sums["detected"],sums["episodes"]),
                    false_groups_per_week=ratio(sums["false_alarm_groups"],sums["exposure_weeks"]),
                    mean_detection_delay_h=ratio(sums["detected_delay_sum_h"],sums["detected"]))
        records.append(dict(site="POOLED",method=method,**sums))
    c=pd.read_csv(a.source_dir/"MainStreet_do_calib_dates.csv",skiprows=1)
    c.start=pd.to_datetime(c.start);c.end=pd.to_datetime(c.end)
    assert len(c)==13 and c.gap.notna().all() and (c.end>c.start).all()
    t,alerts,eligible,label=all_site["MainStreet"]
    for row in c.itertuples():
        if row.start.year!=2017:continue
        m=((t>=row.start)&(t<=row.end)).to_numpy()
        drift.append(dict(start=str(row.start),end=str(row.end),signed_adjustment_mg_l=row.gap,
                          duration_hours=(row.end-row.start).total_seconds()/3600,observed_rows=int(m.sum()),
                          eligible_rows=int((m&eligible).sum()),annotated_rows=int((m&label).sum()),
                          combined_alarm_rows=int((m&alerts["combined"]).sum())))
    out=Path(tempfile.mkdtemp(prefix="L04-E02-LRO-",dir=a.output_root))
    tables={"quality":pd.DataFrame(qc),"metrics":pd.DataFrame(records),"calibration_intervals_2017":pd.DataFrame(drift)}
    outputs={}
    for k,d in tables.items():
        pp=out/f"{k}.csv";d.to_csv(pp,index=False,float_format="%.12g")
        outputs[pp.name]={"rows":len(d),"sha256":sha(pp)}
    e=dict(study="L04-E02",classification="external exploratory observational benchmark",
           utc=datetime.now(timezone.utc).isoformat(),source_doi="10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a",
           source_commit=COMMIT,source_licence="CC BY 4.0 (HydroShare data record)",inputs=inputs,
           selection="Three QC-available annual 2017 site files, after screening label availability, before detector scoring.",
           code_sha256=sha(__file__),protocol_sha256=sha(protocol),
           versions={"python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__},
           unit="mg/L",source_timezone="Mountain Standard Time, preserved as source labels",
           thresholds={"jump_mg_l_per_15min":0.6,"zero_change_run":4},
           calibration_summary={"intervals_all_years":len(c),"min_signed_mg_l":float(c.gap.min()),"max_signed_mg_l":float(c.gap.max()),
                                "mean_absolute_mg_l":float(c.gap.abs().mean()),"intervals_2017":len(drift)},
           outputs=outputs,limitations=["Technician qualifier is not independent sensor-fault truth.",
                  "No redundancy; river sites, not trout raceways; no operational threshold validation.",
                  "Calibration intervals are descriptive context, no drift-detection metric.",
                  "No point-level or source data redistribution; no independent Parquet check."])
    (out/"evidence.json").write_text(json.dumps(e,indent=2)+"\n")
    print("L04 E02 COMPLETE",out)
    print(tables["quality"].to_string(index=False))
    print(tables["metrics"].to_string(index=False))
    print(tables["calibration_intervals_2017"].to_string(index=False))
    print(e["calibration_summary"])
if __name__=="__main__":main()
