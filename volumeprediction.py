import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression   
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("zara clothes cleaned.csv")

# Select all potentially relevant features
features = ["price", "Promotion", "Seasonal", "Product Position", "brand", "terms", "section"]
X = df[features]
y = df["Sales Volume"]

# Apply One-Hot Encoding to all categorical columns
X = pd.get_dummies(X, columns=["Product Position", "brand", "terms", "section"], drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("R2 Score:", r2_score(y_test, y_pred))
print("Mean Absolute Error:", mean_absolute_error(y_test, y_pred))
