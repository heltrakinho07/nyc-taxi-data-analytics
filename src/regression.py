"""NYC taxi fare regression | Phase 04 — independent AI-assisted study.
Run from the repository root; use DATASET_PATH to override the data location.
"""

# Data preparation
# Imports
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, date, timedelta
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, KFold
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
sns.set_theme(style="whitegrid")

# Data preparation
import os
from pathlib import Path
filename = '2017_Yellow_Taxi_Trip_Data.csv'
candidates = [Path(os.environ['DATASET_PATH'])] if 'DATASET_PATH' in os.environ else [Path('data') / filename, Path('../data') / filename, Path(filename), Path('upload') / filename]
csv_path = next((p for p in candidates if p.is_file()), None)
if csv_path is None:
    raise FileNotFoundError(f'Place your authorized sample at data/{filename} or set DATASET_PATH.')
df0 = pd.read_csv(csv_path)
print('Raw dataset dimensions:', df0.shape)

# Data preparation
print("Missing values:", df0.isna().sum().sum())
print("Duplicate rows:", df0.duplicated().sum())
df = df0.drop_duplicates().copy()
print("Cleaned shape:", df.shape)

# Data preparation
for col in ['tpep_pickup_datetime', 'tpep_dropoff_datetime']:
    df[col] = pd.to_datetime(df[col], format='%m/%d/%Y %I:%M:%S %p')

# Data preparation
df['duration'] = (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']).dt.total_seconds() / 60

# Data preparation
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for col, ax in zip(['trip_distance','fare_amount','duration'], axes):
    sns.boxplot(y=df[col], ax=ax, color='#00733F')
    ax.set_title(col)
plt.tight_layout()
plt.show()
print(df[['trip_distance','fare_amount','duration']].describe().round(2))

# Data preparation
df['fare_amount'] = df['fare_amount'].clip(lower=0)

# Data preparation
def cap_outliers(frame, column_list, iqr_factor=6):
    for col in column_list:
        q1, q3 = frame[col].quantile([0.25,0.75])
        bound = q3 + iqr_factor * (q3-q1)
        frame[col] = frame[col].clip(lower=0, upper=bound)
        print(f"{col}: upper cap = {bound:.2f}")
cap_outliers(df, ['fare_amount'])

# Data preparation
df['duration'] = df['duration'].clip(lower=0)

# Data preparation
cap_outliers(df, ['duration'])
df['duration'].describe()

# Exploratory benchmark: route features using the full sample
df['pickup_dropoff'] = df['PULocationID'].astype(str) + ' ' + df['DOLocationID'].astype(str)

# Exploratory benchmark: route features using the full sample
grouped = df.groupby('pickup_dropoff')[['trip_distance']].mean()
grouped.head()

# Exploratory benchmark: route features using the full sample
grouped_dict = grouped.to_dict()['trip_distance']

# Exploratory benchmark: route features using the full sample
df['mean_distance'] = df['pickup_dropoff'].map(grouped_dict)

# Exploratory benchmark: route features using the full sample
duration_dict = df.groupby('pickup_dropoff')['duration'].mean().to_dict()
df['mean_duration'] = df['pickup_dropoff'].map(duration_dict)

# Exploratory benchmark: route features using the full sample
df['day'] = df['tpep_pickup_datetime'].dt.day_name()
df['month'] = df['tpep_pickup_datetime'].dt.month_name()

# Exploratory benchmark: route features using the full sample
df['rush_hour'] = df['tpep_pickup_datetime'].dt.hour

# Exploratory benchmark: route features using the full sample
def rush_hourizer(hour):
    return int(6 <= hour < 10 or 16 <= hour < 20)

# Exploratory benchmark: route features using the full sample
df['rush_hour'] = df['rush_hour'].apply(rush_hourizer)
df.loc[df['tpep_pickup_datetime'].dt.dayofweek >= 5, 'rush_hour'] = 0
df['rush_hour'].value_counts()

# Exploratory benchmark: route features using the full sample
df2 = df[['VendorID','passenger_count','fare_amount','mean_distance','mean_duration','rush_hour']].copy()
df2.info()

# Exploratory benchmark: route features using the full sample
df2.corr(numeric_only=True).round(3)

# Exploratory benchmark: route features using the full sample
plt.figure(figsize=(7,5))
sns.heatmap(df2.corr(numeric_only=True), annot=True, fmt='.2f', cmap='vlag', center=0)
plt.title('Feature correlations')
plt.tight_layout()
plt.show()

# Exploratory benchmark: route features using the full sample
X = df2.drop(columns='fare_amount').copy()
y = df2['fare_amount'].copy()

# Exploratory benchmark: route features using the full sample
X['VendorID'] = X['VendorID'].astype(str)
X = pd.get_dummies(X, drop_first=True, dtype=int)

# Exploratory benchmark: route features using the full sample
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=0)
print('Training:', X_train.shape, 'Testing:', X_test.shape)

# Exploratory benchmark: route features using the full sample
scaler = StandardScaler().fit(X_train)
X_train_scaled = scaler.transform(X_train)

# Exploratory benchmark: route features using the full sample
lr = LinearRegression().fit(X_train_scaled, y_train)

# Exploratory benchmark: route features using the full sample
def evaluate(actual, predicted):
    return {'R²':r2_score(actual,predicted),
            'RSS':np.sum((np.asarray(actual)-np.asarray(predicted))**2),
            'MAE':mean_absolute_error(actual,predicted),
            'MSE':mean_squared_error(actual,predicted),
            'RMSE':np.sqrt(mean_squared_error(actual,predicted))}
y_pred_train = lr.predict(X_train_scaled)
train_metrics = evaluate(y_train,y_pred_train)
print(pd.Series(train_metrics).round(4))

# Exploratory benchmark: route features using the full sample
X_test_scaled = scaler.transform(X_test)

# Exploratory benchmark: route features using the full sample
y_pred_test = lr.predict(X_test_scaled)
test_metrics = evaluate(y_test,y_pred_test)
print(pd.Series(test_metrics).round(4))

# Exploratory benchmark: route features using the full sample
results = pd.DataFrame({'actual':y_test, 'predicted':y_pred_test})
results['residual'] = results['actual'] - results['predicted']

# Exploratory benchmark: route features using the full sample
fig, ax = plt.subplots(figsize=(6,6))
sns.scatterplot(data=results,x='actual',y='predicted',alpha=.3,s=15,ax=ax)
lo,hi = min(results.actual.min(),results.predicted.min()),max(results.actual.max(),results.predicted.max())
ax.plot([lo,hi],[lo,hi],'--',color='firebrick')
ax.set_title('Actual vs. predicted fare (USD)')
plt.show()

# Exploratory benchmark: route features using the full sample
plt.figure(figsize=(7,4))
sns.histplot(results['residual'],bins=50)
plt.title('Distribution of residuals (USD)')
plt.show()

# Exploratory benchmark: route features using the full sample
print('Mean residual:', results['residual'].mean())

# Exploratory benchmark: route features using the full sample
plt.figure(figsize=(7,4))
sns.scatterplot(data=results,x='predicted',y='residual',s=15,alpha=.3)
plt.axhline(0,color='firebrick',linestyle='--')
plt.title('Residuals vs. predicted fares')
plt.show()

# Exploratory benchmark: route features using the full sample
coefficients = pd.DataFrame({'feature':X.columns, 'standardized_coefficient':lr.coef_, 'coefficient_original_units':lr.coef_/scaler.scale_})
coefficients.sort_values('standardized_coefficient', key=abs, ascending=False)

# Leakage-aware evaluation: training history only
train_idx, test_idx = train_test_split(df.index, test_size=.2, random_state=0)
raw = df0.loc[df.index].copy()
for col in ['tpep_pickup_datetime','tpep_dropoff_datetime']:
    raw[col] = pd.to_datetime(raw[col], format='%m/%d/%Y %I:%M:%S %p')
raw['duration'] = (raw['tpep_dropoff_datetime'] - raw['tpep_pickup_datetime']).dt.total_seconds()/60
raw['route'] = raw['PULocationID'].astype(str)+' '+raw['DOLocationID'].astype(str)
raw['rush_hour'] = ((raw['tpep_pickup_datetime'].dt.dayofweek<5) & raw['tpep_pickup_datetime'].dt.hour.map(rush_hourizer).astype(bool)).astype(int)
target = raw['fare_amount'].clip(lower=0)
q1,q3 = target.loc[train_idx].quantile([.25,.75])
fare_cap = q3+6*(q3-q1)
y_tr = target.loc[train_idx].clip(upper=fare_cap)
y_te = target.loc[test_idx].clip(upper=fare_cap)
features = ['passenger_count','rush_hour','VendorID']
def route_features(history, query):
    history = history.copy()
    duration = history['duration'].clip(lower=0)
    a,b = duration.quantile([.25,.75])
    history['duration'] = duration.clip(upper=b+6*(b-a))
    agg = history.groupby('route')[['trip_distance','duration']].mean()
    result = query[features].copy()
    result['mean_distance'] = query['route'].map(agg['trip_distance']).fillna(history['trip_distance'].mean())
    result['mean_duration'] = query['route'].map(agg['duration']).fillna(history['duration'].mean())
    result['VendorID_2'] = result.pop('VendorID').eq(2).astype(int)
    return result
train_raw = raw.loc[train_idx]
folds = KFold(n_splits=5, shuffle=True, random_state=0)
parts = [route_features(train_raw.iloc[a],train_raw.iloc[b]) for a,b in folds.split(train_raw)]
X_tr = pd.concat(parts).loc[train_idx]
X_te = route_features(train_raw,raw.loc[test_idx])
strict_scaler = StandardScaler().fit(X_tr)
strict_model = LinearRegression().fit(strict_scaler.transform(X_tr),y_tr)
strict_pred = strict_model.predict(strict_scaler.transform(X_te))
strict_metrics = evaluate(y_te,strict_pred)
raw_metrics = evaluate(raw.loc[test_idx,'fare_amount'],strict_pred)
unseen = (~raw.loc[test_idx,'route'].isin(train_raw['route'])).mean()
comparison = pd.DataFrame({'Course workflow':test_metrics, 'Leakage-aware (capped target)':strict_metrics, 'Leakage-aware (original target)':raw_metrics}).T
print(comparison.round(4))
print(f"Test trips with unseen routes: {unseen:.1%}")
