import pandas as pd


df = pd.read_csv("store_sales.csv")


print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nRows and Columns:")
print(df.shape)
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("store_sales.csv")

# Create LabelEncoder
encoder = LabelEncoder()

# Convert text columns into numbers
categorical_columns = [
    "Gender",
    "Category",
    "ItemPurchased",
    "Season",
    "PaymentMethod"
]

for col in categorical_columns:
    df[col] = encoder.fit_transform(df[col])

print(df.head())
# Features (Input)
X = df.drop("Amount", axis=1)

# Target (Output)
y = df["Amount"]

print("Features Shape:", X.shape)
print("Target Shape:", y.shape)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print(X_train.shape)
print(X_test.shape)
from sklearn.ensemble import RandomForestRegressor

# Create model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

print("Model trained successfully!")
# Predict
predictions = model.predict(X_test)

print("First 10 Predictions:")
print(predictions[:10])
from sklearn.metrics import mean_absolute_error, r2_score

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Absolute Error:", mae)
print("R² Score:", r2)
import joblib

joblib.dump(model, "business_model.pkl")

print("Model saved successfully!")

