import pandas as pd
import yfinance as yf
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
import joblib
from sklearn.metrics import mean_squared_error, r2_score

# Download stock data
stock = "TCS.NS"
data = yf.download(stock, period="5y")

# Remove MultiIndex columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Create target column (Tomorrow's Close)
data["Target"] = data["Close"].shift(-1)

# Remove last row (Target will be NaN)
data = data.dropna()

# Features
X = data[["Open", "High", "Low", "Volume"]]

# Target
y = data["Target"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train XGBoost Model
model = XGBRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Evaluation
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("\nModel Performance")
print("-" * 30)
print(f"RMSE : {rmse:.2f}")
print(f"R² Score : {r2:.4f}")

# Predict Tomorrow's Price
latest = X.iloc[[-1]]
tomorrow_price = model.predict(latest)

print("\nCurrent Close Price :", data['Close'].iloc[-1])
print("Predicted Tomorrow Close Price :", round(float(tomorrow_price[0]), 2))
joblib.dump(model, "xgboost_model.pkl")

print("\nModel saved successfully!")
# Create DataFrame for Power BI
prediction_df = pd.DataFrame({
    "Current Price": [float(data["Close"].iloc[-1])],
    "Predicted Price": [float(tomorrow_price[0])],
    "RMSE": [rmse],
    "R2 Score": [r2]
})

# Save to CSV
prediction_df.to_csv("prediction.csv", index=False)

print("\nprediction.csv created successfully!")