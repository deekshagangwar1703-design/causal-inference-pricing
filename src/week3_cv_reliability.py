import numpy as np
from sklearn.linear_model import LassoCV, LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import KFold
from src.data_loader import load_pricing_data

df = load_pricing_data()
Y = df["Revenue"].values
T = df["Treatment"].values
X = df[["Competitor_Price"]].values

kf = KFold(n_splits=5, shuffle=True, random_state=42)
y_preds = np.zeros_like(Y, dtype=float)
t_preds = np.zeros_like(T, dtype=float)

for train_idx, test_idx in kf.split(X):
    my = LassoCV(cv=3).fit(X[train_idx], Y[train_idx])
    mt = LinearRegression().fit(X[train_idx], T[train_idx])
    y_preds[test_idx] = my.predict(X[test_idx])
    t_preds[test_idx] = mt.predict(X[test_idx])

cv_rmse = float(np.sqrt(mean_squared_error(Y, y_preds)))
cv_r2 = float(r2_score(Y, y_preds))
dml_ate = float(np.sum((T - t_preds) * (Y - y_preds)) / np.sum((T - t_preds) ** 2))

print("5-Fold Cross-Validation Outcome RMSE:", round(cv_rmse, 2))
print("5-Fold Cross-Validation Outcome R2:", round(cv_r2, 4))
print("5-Fold Cross-Validated DML ATE:", round(dml_ate, 2))
