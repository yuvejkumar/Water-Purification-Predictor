import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# load dataset
df = pd.read_excel("water_purification_dataset.xlsx")

# features and target
X = df[['DO_mg_L', 'COD_mg_L', 'current_recirculation']]
y = df['required_total_recirculation']

# split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# predictions
y_pred = model.predict(X_test)

# evaluation
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("R2 Score:", r2)

# save model
joblib.dump(model, "water_model.pkl")

# graph: actual vs predicted
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Recirculation")
plt.ylabel("Predicted Recirculation")
plt.title("Actual vs Predicted")
plt.show()
