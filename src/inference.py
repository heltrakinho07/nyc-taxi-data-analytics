"""Phase 03: observational comparison of fares by payment type."""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from eda import prepare

def comparison(d):
    a=d.loc[d.payment_type.eq(1),"fare_amount"].dropna().to_numpy(float)
    b=d.loc[d.payment_type.eq(2),"fare_amount"].dropna().to_numpy(float)
    if min(len(a),len(b))<2: raise ValueError("Each group requires at least two readings")
    n,m=len(a),len(b)
    va,vb=a.var(ddof=1),b.var(ddof=1)
    se=np.sqrt(va/n+vb/m)
    t=stats.ttest_ind(a,b,equal_var=False)
    if not np.isfinite(t.statistic):raise ValueError("Nonfinite test")
    df=(va/n+vb/m)**2/((va/n)**2/(n-1)+(vb/m)**2/(m-1))
    delta=a.mean()-b.mean()
    half=stats.t.ppf(.975,df)*se
    pooled=np.sqrt(((n-1)*va+(m-1)*vb)/(n+m-2))
    # Hedges g with conventional small-sample correction using pooled SD.
    g=(delta/pooled)*(1-3/(4*(n+m)-9))
    def describe(x):
        return {"n":len(x),"mean":float(x.mean()),"median":float(np.median(x)),
                "sd":float(x.std(ddof=1)),"q1":float(np.quantile(x,.25)),
                "q3":float(np.quantile(x,.75))}
    return {"card":describe(a),"cash":describe(b),"difference_usd":float(delta),
            "standard_error":float(se),"t_statistic":float(t.statistic),"degrees_freedom":float(df),
            "p_value_two_sided":float(t.pvalue),"ci95_low":float(delta-half),"ci95_high":float(delta+half),
            "hedges_g":float(g),"reject_null_alpha_005":bool(t.pvalue<.05)}

def analyze(csv,out):
    out=Path(out)
    for path in ["results/phase_03","visualizations/phase_03"]: (out/path).mkdir(parents=True,exist_ok=True)
    raw,d,flags=prepare(csv)
    s=d[~d.screening_flag]
    scenarios={"raw":d,"screened":s,"screened_standard_rate":s[s.RatecodeID.eq(1)]}
    results={key:comparison(frame) for key,frame in scenarios.items()}
    payload={"source_sha256":hashlib.sha256(Path(csv).read_bytes()).hexdigest(),
             "raw_rows":len(raw),"screened_rows":len(s),"excluded_other_payment_raw":int((~d.payment_type.isin([1,2])).sum()),
             "alpha":.05,"hypothesis":"H0: mean fares equal; H1: mean fares differ",
             "design":"observational; Welch independent two-sample t-test, two-sided; trip-level independence assumed",
             "scenarios":results}
    root=out/"results/phase_03"
    (root/"summary.json").write_text(json.dumps(payload,indent=2,allow_nan=False)+"\n")
    pd.DataFrame([{"scope":key,**{k:v for k,v in val.items() if k not in ["card","cash"]},
                   "card_n":val["card"]["n"],"cash_n":val["cash"]["n"],
                   "card_mean":val["card"]["mean"],"cash_mean":val["cash"]["mean"]} for key,val in results.items()]).to_csv(root/"welch_sensitivity.csv",index=False)
    # Publish aggregated fixed bins; no individual trips or identifiers.
    bins=[-np.inf,0,5,10,15,20,25,30,40,50,75,100,np.inf]
    labels=["<0","0–<5","5–<10","10–<15","15–<20","20–<25","25–<30","30–<40","40–<50","50–<75","75–<100","100+"]
    binsrows=[]
    for key,frame in scenarios.items():
        for code,name in [(1,"Card"),(2,"Cash")]:
            vals=frame.loc[frame.payment_type.eq(code),"fare_amount"]
            counts=pd.cut(vals,bins=bins,labels=labels,right=False).value_counts(sort=False)
            for label,count in counts.items():
                # Hide rare cells; never turn them into zeros.
                binsrows.append({"scope":key,"payment":name,"fare_bin_usd":str(label),"count":int(count) if count>=5 else None,
                                 "percent":float(count/len(vals)*100) if count>=5 else None,"suppressed":bool(count<5)})
    hist=pd.DataFrame(binsrows)
    hist.to_csv(root/"fare_distribution.csv",index=False)
    plt.rcParams.update({"svg.fonttype":"none","axes.spines.top":False,"axes.spines.right":False,"font.family":"DejaVu Sans"})
    target=out/"visualizations/phase_03"
    def save(fig,name):
        fig.tight_layout();fig.savefig(target/name,bbox_inches="tight",metadata={"Date":None});plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4))
    z=results["raw"];names=["Credit card","Cash"];means=[z["card"]["mean"],z["cash"]["mean"]]
    bars=ax.barh(names,means,color=["#195D86","#C46B28"]);ax.bar_label(bars,fmt="$%.2f",padding=4)
    ax.set(xlabel="Mean metered fare (USD)",title="Observed mean fare by payment type | raw sample",xlim=(0,max(means)*1.17))
    save(fig,"mean_fare.svg")
    fig,ax=plt.subplots(figsize=(8,4))
    for i,(key,v) in enumerate(results.items()):
        x=v["difference_usd"]
        ax.errorbar(x,i,xerr=[[x-v["ci95_low"]],[v["ci95_high"]-x]],fmt="o",capsize=5,color="#195D86")
    ax.axvline(0,color="#7B8794",linestyle="--")
    ax.set_yticks(range(3),["Raw","Screened","Screened · standard rate"])
    ax.set(xlabel="Card minus cash mean fare (USD) | 95% Welch CI",title="Sensitivity of observed difference")
    save(fig,"welch_confidence_intervals.svg")
    fig,ax=plt.subplots(figsize=(10,4.5))
    tab=hist[hist.scope.eq("raw")]
    for payment,color in [("Card","#195D86"),("Cash","#C46B28")]:
        h=tab[tab.payment.eq(payment)]
        ax.plot(range(len(h)),h.percent,"o-",label=payment,color=color)
    ax.set_xticks(range(len(labels)),labels,rotation=35,ha="right")
    ax.set(xlabel="Fare bins (USD)",ylabel="Share of payment group (%)",title="Fare distribution | rare cells (<5) suppressed")
    ax.legend();save(fig,"fare_distribution.svg")
    return payload,hist

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv",type=Path);p.add_argument("--out",type=Path,default=Path("."))
    args=p.parse_args();data,_=analyze(args.csv,args.out);print(json.dumps(data,indent=2))
