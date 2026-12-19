"""Phase 02 — reproducible exploratory analysis / análise exploratória.
Run: python src/eda.py data/2017_Yellow_Taxi_Trip_Data.csv
The original CSV is never modified; trip-level Tableau export remains local.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATE_FORMAT = "%m/%d/%Y %I:%M:%S %p"
METRICS = ["duration_minutes", "trip_distance", "fare_amount", "total_amount", "tip_amount"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def prepare(path):
    raw = pd.read_csv(path)
    d = raw.copy()
    for c in ["tpep_pickup_datetime", "tpep_dropoff_datetime"]:
        d[c] = pd.to_datetime(d[c], format=DATE_FORMAT, errors="coerce")
    p = d.tpep_pickup_datetime
    d["duration_minutes"] = (d.tpep_dropoff_datetime - p).dt.total_seconds()/60
    d["speed_mph"] = d.trip_distance / (d.duration_minutes/60).where(d.duration_minutes.gt(0))
    d["month"] = p.dt.month
    d["quarter"] = p.dt.quarter
    d["weekday"] = p.dt.day_name()
    d["hour"] = p.dt.hour
    flags = pd.DataFrame({
        "invalid_timestamp": p.isna() | d.tpep_dropoff_datetime.isna(),
        "nonpositive_duration": d.duration_minutes.le(0),
        "nonpositive_distance": d.trip_distance.le(0),
        "nonpositive_fare": d.fare_amount.le(0),
        "negative_total": d.total_amount.lt(0),
        "nonpositive_passengers": d.passenger_count.le(0),
        "speed_over_80_mph": d.speed_mph.gt(80),
        "duplicate_row": raw.duplicated(),
        "missing_core": d[["duration_minutes","trip_distance","fare_amount","total_amount","passenger_count"]].isna().any(axis=1),
    })
    d["screening_flag"] = flags.any(axis=1)
    return raw, d, flags

def iqr_table(d):
    rows = []
    for col in METRICS:
        a = d[col].dropna()
        q1, q3 = a.quantile([.25,.75])
        iqr = q3-q1
        lo, hi = q1-1.5*iqr, q3+1.5*iqr
        rows.append(dict(metric=col,q1=q1,q3=q3,iqr=iqr,lower=lo,upper=hi,
                         below=int(a.lt(lo).sum()),above=int(a.gt(hi).sum()),
                         flagged=int((a.lt(lo)|a.gt(hi)).sum())))
    return pd.DataFrame(rows).set_index("metric")

def scope_metrics(d):
    return dict(trips=len(d), recorded_total_usd=round(float(d.total_amount.sum()),2),
                duration_mean=float(d.duration_minutes.mean()),duration_median=float(d.duration_minutes.median()),
                distance_mean=float(d.trip_distance.mean()),fare_mean=float(d.fare_amount.mean()),
                fare_median=float(d.fare_amount.median()),distance_fare_pearson=float(d.trip_distance.corr(d.fare_amount)))

def grouped(d,col,order=None):
    t = d.groupby(col).agg(trips=("total_amount","size"), recorded_total_usd=("total_amount","sum"),
                            mean_fare_usd=("fare_amount","mean"), median_duration_min=("duration_minutes","median"))
    if order is not None: t=t.reindex(order)
    return t.round(4)

def make_plots(d,eligible,scopes,monthly,quarter,weekday,bins,output):
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,
                         "axes.spines.right":False,"svg.fonttype":"none","axes.titleweight":"bold",
                         "axes.labelcolor":"#20354a","xtick.color":"#20354a","ytick.color":"#20354a"})
    blue,orange,grey="#005A8D","#B45309","#64748B"
    def save(fig,name):
        fig.tight_layout(pad=2);fig.savefig(output/f"{name}.svg",bbox_inches="tight");plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,zoom in zip(axes,[False,True]):
        bp=ax.boxplot([d.duration_minutes.dropna(),eligible.duration_minutes.dropna()],vert=False,
                   showfliers=not zoom,
                   patch_artist=True,boxprops={"facecolor":"#D3E8F5","edgecolor":blue},
                   medianprops={"color":orange,"linewidth":2},flierprops={"markersize":1.4,"alpha":.25})
        ax.set_yticks([1,2],["Raw / Original","Screened / Triagem"])
        for artist in bp["fliers"]:artist.set_rasterized(True)
        ax.set_title("Central range / Região central" if zoom else "Full range / Amplitude total")
        if zoom: ax.set_xlim(-2,50)
        ax.set_xlabel("Minutes / Minutos");ax.grid(axis="x",alpha=.2)
    fig.suptitle("Trip duration boxplots / Boxplots da duração",fontsize=14,fontweight="bold")
    save(fig,"duration_boxplot")
    fig,axes=plt.subplots(2,1,figsize=(10,6),sharex=True)
    m=monthly.index
    axes[0].plot(m,monthly.trips,marker="o",color=blue,lw=2);axes[0].set_ylabel("Trips / Viagens")
    axes[1].plot(m,monthly.recorded_total_usd,marker="s",color=orange,lw=2);axes[1].set_ylabel("USD (recorded / registado)")
    axes[1].set_xticks(range(1,13));axes[1].set_xlabel("Month / Mês (2017)")
    for ax in axes:ax.grid(alpha=.2)
    fig.suptitle("Monthly demand and charges / Viagens e cobranças mensais",fontsize=14,fontweight="bold")
    save(fig,"monthly_trends")
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    axes[0].bar(quarter.index,quarter.trips,color=blue);axes[0].set_xticks(range(1,5));axes[0].set_xlabel("Quarter / Trimestre");axes[0].set_ylabel("Trips / Viagens")
    axes[1].bar(range(7),weekday.trips,color=blue);axes[1].set_xticks(range(7),["Mon/Seg","Tue/Ter","Wed/Qua","Thu/Qui","Fri/Sex","Sat/Sáb","Sun/Dom"],rotation=30);axes[1].set_ylabel("Trips / Viagens")
    fig.suptitle("Quarter and weekday / Trimestre e dia da semana",fontsize=14,fontweight="bold")
    save(fig,"quarter_weekday")
    fig,axes=plt.subplots(1,3,figsize=(12,4))
    for ax,col,label,limit in zip(axes,["trip_distance","fare_amount","duration_minutes"],["Distance / Distância (mi)","Fare / Tarifa (USD)","Duration / Duração (min)"],[20,80,90]):
        a=d[col];shown=a.between(0,limit)
        ax.hist(a[shown],bins=30,range=(0,limit),color=blue,edgecolor="white")
        ax.set_xlabel(label);ax.set_ylabel("Records / Registos");ax.set_title(f"{int((~shown).sum()):,} outside / fora")
    fig.suptitle("Raw distributions (display limits) / Distribuições (limites visuais)",fontsize=14,fontweight="bold")
    save(fig,"histograms")
    fig,ax=plt.subplots(figsize=(9,5))
    size=12+5*np.sqrt(bins.trips)
    ax.scatter(bins.mean_distance_mi,bins.mean_fare_usd,s=size,c=blue,alpha=.7,edgecolors="#20354a",linewidths=.5)
    ax.set(xlabel="Mean distance / Distância média (mi)",ylabel="Mean fare / Tarifa média (USD)",title="Distance–fare: 0.5 mi bins / Classes de 0,5 mi")
    ax.grid(alpha=.2)
    ax.text(.02,.97,"Size = trip count / tamanho = contagem\nScreened sample / Amostra em triagem",transform=ax.transAxes,va="top",fontsize=9)
    save(fig,"distance_fare_scatter")
    fig,ax=plt.subplots(figsize=(9,4))
    labels=["Raw / Original","Screened / Triagem","Screened + ≤120 min / ≤120 min","Screened + IQR duration / Duração IQR"]
    vals=[scopes[k]["fare_mean"] for k in ["raw","screened","screened_duration_le_120","screened_duration_iqr"]]
    ax.barh(labels,vals,color=[grey,blue,orange,blue]);ax.invert_yaxis()
    ax.bar_label(ax.containers[0],fmt="$%.2f",padding=3);ax.set_xlim(0,max(vals)*1.16)
    ax.set_xlabel("Mean fare / Tarifa média (USD)");ax.set_title("Sensitivity to screening / Sensibilidade aos filtros")
    save(fig,"sensitivity")

def analyze(path,output="outputs/phase_02",public=None):
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    raw,d,flags=prepare(path)
    eligible=d.loc[~d.screening_flag].copy()
    iqr_raw=iqr_table(d);iqr_eligible=iqr_table(eligible)
    duration=iqr_eligible.loc["duration_minutes"]
    variants={"raw":d,"screened":eligible,
              "screened_duration_le_120":eligible[eligible.duration_minutes.le(120)],
              "screened_duration_iqr":eligible[eligible.duration_minutes.between(duration.lower,duration.upper)]}
    scopes={k:scope_metrics(v) for k,v in variants.items()}
    monthly=grouped(d,"month",range(1,13));quarter=grouped(d,"quarter",range(1,5))
    weekday=grouped(d,"weekday",DAYS);hourly=grouped(d,"hour",range(24))
    pu=d.PULocationID.value_counts().rename("trips").to_frame()
    do=d.DOLocationID.value_counts().rename("trips").to_frame()
    # Public aggregate scatter; every dot is a distance bin, not one trip.
    bins=eligible.assign(distance_bin_lower_mi=np.floor(eligible.trip_distance*2)/2).groupby("distance_bin_lower_mi").agg(
        trips=("fare_amount","size"),mean_distance_mi=("trip_distance","mean"),mean_fare_usd=("fare_amount","mean"),
        median_fare_usd=("fare_amount","median")).reset_index()
    # Suppress groups with <5 trips in public export, without altering local analysis.
    safe_bins=bins[bins.trips.ge(5)].copy()
    local=eligible[["trip_distance","fare_amount","duration_minutes","month","quarter","weekday","hour","payment_type"]].copy()
    local.insert(0,"local_trip_key",range(1,len(local)+1))
    local.to_csv(out/"tableau_trip_level_LOCAL.csv",index=False)
    tabs={"iqr_raw":iqr_raw,"iqr_screened":iqr_eligible,"monthly":monthly,"quarterly":quarter,
          "weekday":weekday,"hourly":hourly,"pickup_zones":pu,"dropoff_zones":do,
          "screening_flags":flags.sum().rename("records").to_frame(),"scatter_bins":safe_bins}
    for name,t in tabs.items(): t.to_csv(out/f"{name}.csv",index=name!="scatter_bins")
    summary={"source_sha256":hashlib.sha256(Path(path).read_bytes()).hexdigest(),"source_rows":len(raw),
             "source_columns":len(raw.columns),"screening_flag_counts":{k:int(v) for k,v in flags.sum().items()},
             "screened_out":int(d.screening_flag.sum()),"scopes":scopes,
             "iqr_raw":iqr_raw.reset_index().to_dict("records"),"iqr_screened":iqr_eligible.reset_index().to_dict("records"),
             "monthly":monthly.reset_index().to_dict("records"),"quarterly":quarter.reset_index().to_dict("records"),
             "weekday":weekday.reset_index().to_dict("records"),"hourly":hourly.reset_index().to_dict("records"),
             "correlation_raw":d[METRICS].corr().round(6).to_dict(),
             "correlation_screened":eligible[METRICS].corr().round(6).to_dict(),
             "top_pickups": [{"zone":int(k),"trips":int(v)} for k,v in pu.trips.head(10).items()],
             "top_dropoffs":[{"zone":int(k),"trips":int(v)} for k,v in do.trips.head(10).items()],
             "scatter_public_bins":len(safe_bins),"scatter_public_trips":int(safe_bins.trips.sum()),
             "scatter_suppressed_bins":int(len(bins)-len(safe_bins)),"scatter_suppressed_trips":int(bins.trips.sum()-safe_bins.trips.sum())}
    assert len(d)==len(raw)
    assert len(eligible)+summary["screened_out"]==len(raw)
    assert monthly.trips.sum()==len(raw)==quarter.trips.sum()==weekday.trips.sum()==hourly.trips.sum()
    assert bins.trips.sum()==len(eligible)
    assert flags.any(axis=1).equals(d.screening_flag)
    (out/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False),encoding="utf-8")
    make_plots(d,eligible,scopes,monthly,quarter,weekday,safe_bins,out)
    if public:
        root=Path(public)
        import shutil
        for name in ("results/phase_02","visualizations/phase_02","tableau"): (root/name).mkdir(parents=True,exist_ok=True)
        shutil.copy(out/"summary.json",root/"results/phase_02/summary.json")
        for p in out.glob("*.svg"):shutil.copy(p,root/"visualizations/phase_02"/p.name)
        safe_bins.round(6).to_csv(root/"tableau/scatter_bins.csv",index=False)
    return d,eligible,tabs,summary

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv");parser.add_argument("--output",default="outputs/phase_02")
    parser.add_argument("--public",help="Optional repository root for aggregate artifacts only")
    args=parser.parse_args()
    _,_,_,summary=analyze(args.csv,args.output,args.public)
    print(json.dumps(summary["scopes"],indent=2))
