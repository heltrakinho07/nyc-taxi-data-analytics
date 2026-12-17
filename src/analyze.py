"""NYC TLC sample audit / Auditoria da amostra NYC TLC.
Run: python src/analyze.py data/2017_Yellow_Taxi_Trip_Data.csv
"""
import argparse
import json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

COMPONENTS = ["fare_amount", "extra", "mta_tax", "tip_amount",
              "tolls_amount", "improvement_surcharge"]
DATE_FORMAT = "%m/%d/%Y %I:%M:%S %p"

def analyze(path, output="outputs"):
    out = Path(output)
    out.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(path)
    profile = pd.DataFrame({"dtype": raw.dtypes.astype(str),
                            "non_null": raw.notna().sum(),
                            "missing": raw.isna().sum(),
                            "unique": raw.nunique()})
    df = raw.rename(columns={"Unnamed: 0": "source_row_id"}).copy()
    for c in ["tpep_pickup_datetime", "tpep_dropoff_datetime"]:
        df[c] = pd.to_datetime(df[c], format=DATE_FORMAT, errors="coerce")
    pickup = df.tpep_pickup_datetime
    df["duration_minutes"] = (df.tpep_dropoff_datetime-pickup).dt.total_seconds()/60
    df["distance_km"] = df.trip_distance*1.609344
    df["average_speed_mph"] = df.trip_distance/(df.duration_minutes/60).where(df.duration_minutes>0)
    df["fare_per_mile"] = df.fare_amount.where(df.fare_amount>=0)/df.trip_distance.where(df.trip_distance>0)
    df["pickup_hour"] = pickup.dt.hour
    df["pickup_month"] = pickup.dt.month
    df["pickup_weekday"] = pickup.dt.day_name()
    df["is_weekend"] = pickup.dt.dayofweek.ge(5).where(pickup.notna())
    flags = pd.DataFrame({
        "zero_distance": df.trip_distance.eq(0),
        "negative_fare": df.fare_amount.lt(0),
        "zero_fare": df.fare_amount.eq(0),
        "negative_total": df.total_amount.lt(0),
        "zero_passenger": df.passenger_count.eq(0),
        "nonpositive_duration": df.duration_minutes.le(0),
        "duration_over_120min": df.duration_minutes.gt(120),
        "speed_over_80mph": df.average_speed_mph.gt(80),
        "rate_outside_1_to_6": ~df.RatecodeID.isin(range(1,7)),
        "fare_over_100usd": df.fare_amount.gt(100),
        "total_component_difference": (df[COMPONENTS].sum(axis=1)-df.total_amount).abs().gt(.011),
    })
    df["requires_review"] = flags.any(axis=1)
    cols = ["trip_distance","fare_amount","total_amount","duration_minutes"]
    top_dist = df.nlargest(20,"trip_distance")
    top_total = df.nlargest(20,"total_amount")
    low_total = df.nsmallest(20,"total_amount")
    payment = df.groupby("payment_type").agg(trips=("fare_amount","size"),mean_fare=("fare_amount","mean"),mean_recorded_tip=("tip_amount","mean"))
    vendor = df.groupby("VendorID").total_amount.agg(["size","mean"])
    credit = df[df.payment_type.eq(1)].groupby("passenger_count").tip_amount.agg(["size","mean"])
    passenger = df.groupby("passenger_count").tip_amount.agg(["size","mean"])
    monthly = pickup.dt.month.value_counts().sort_index()
    hourly = pickup.dt.hour.value_counts().sort_index()
    corr = df[["trip_distance","fare_amount","total_amount"]].corr()
    tables = {"column_profile":profile,"raw_statistics":raw.describe().T,
              "statistics":df[cols].describe().T,"quality_flags":flags.sum().to_frame("count"),
              "payment":payment,"vendor":vendor,"credit_card_tips_by_passenger":credit,
              "all_recorded_tips_by_passenger":passenger,"monthly":monthly.to_frame("trips"),
              "hourly":hourly.to_frame("trips"),"correlation":corr,
              "longest_20":top_dist[cols],"highest_total_20":top_total[cols],
              "lowest_total_20":low_total[cols]}
    for name, table in tables.items():
        table.to_csv(out/f"{name}.csv",index=name not in ["longest_20","highest_total_20","lowest_total_20"])
    summary = {"rows":len(raw),"columns":len(raw.columns),
               "missing_cells":int(raw.isna().sum().sum()),"duplicates":int(raw.duplicated().sum()),
               "unique_ids":int(df.source_row_id.nunique()),
               "flagged":int(df.requires_review.sum()),"flagged_pct":float(df.requires_review.mean()*100),
               "recorded_total_usd":float(round(df.total_amount.sum(),2)),
               "mean_fare":float(df.fare_amount.mean()),"median_fare":float(df.fare_amount.median()),
               "mean_distance_mi":float(df.trip_distance.mean()),"median_duration_min":float(df.duration_minutes.median()),
               "distance_fare_pearson":float(corr.loc["trip_distance","fare_amount"]),
               "top20_overlap":len(set(top_dist.index)&set(top_total.index)),
               "unparsed_pickup":int(pickup.isna().sum()),
               "unparsed_dropoff":int(df.tpep_dropoff_datetime.isna().sum())}
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    def save(series, name, title, xlabel, kind="bar"):
        ax = series.plot(kind=kind, title=title, figsize=(9,4))
        ax.set_xlabel(xlabel)
        ax.set_ylabel("Trips / Viagens")
        ax.figure.tight_layout()
        ax.figure.savefig(out/f"{name}.png",dpi=160)
        plt.close(ax.figure)
    save(monthly,"monthly_trips","Monthly trips / Viagens mensais","Month / Mês")
    save(hourly,"hourly_trips","Hourly trips / Viagens por hora","Hour / Hora","line")
    save(payment.trips,"payment_methods","Payment methods / Métodos de pagamento","Payment code / Código")
    ax=df.fare_amount.plot.hist(bins=80,range=(0,100),figsize=(9,4),title="Fare distribution / Distribuição tarifária (0–100 USD)")
    ax.set_xlabel("USD")
    ax.figure.tight_layout()
    ax.figure.savefig(out/"fare_distribution.png",dpi=160)
    plt.close(ax.figure)
    fig, ax = plt.subplots(figsize=(6,5))
    image = ax.imshow(corr,vmin=-1,vmax=1,cmap="coolwarm")
    ax.set_xticks(range(len(corr)),corr.columns,rotation=30,ha="right")
    ax.set_yticks(range(len(corr)),corr.index)
    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j,i,f"{corr.iloc[i,j]:.3f}",ha="center",va="center")
    fig.colorbar(image,ax=ax)
    fig.tight_layout()
    fig.savefig(out/"correlation_matrix.png",dpi=160)
    plt.close(fig)
    assert len(raw)==len(df)
    return df, tables, summary

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--output",default="outputs")
    args=parser.parse_args()
    _,_,summary=analyze(args.csv,args.output)
    print(json.dumps(summary,indent=2))
