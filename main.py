import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


diabetes = load_diabetes()



df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

print("--- EXERCIȚIUL 2: Primele 5 rânduri ---")
print(df.head())



print("\n--- EXERCIȚIUL 3: Caracteristici disponibile ---")
print(diabetes.feature_names)



print("\n--- EXERCIȚIUL 4: Informații statistice globale ---")
print(df.describe())

print("\n--- Accesare punctuală (Exemplu pentru BMI) ---")
print(f"Media: {df['bmi'].mean()}")
print(f"Deviația standard: {df['bmi'].std()}")
print(f"Minimul: {df['bmi'].min()}")



sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.histplot(df['bmi'], kde=True, color='skyblue')
plt.title('Exercițiul 5: Distribuția BMI')
plt.xlabel('BMI (Scalat)')
plt.ylabel('Frecvență')
plt.tight_layout()
plt.show()



plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['age'], df['bmi'], c=df['target'], cmap='viridis', alpha=0.8)
plt.colorbar(scatter, label='Target (Scor Diabet)')
plt.title('Exercițiul 6: BMI și Vârstă în funcție de Target')
plt.xlabel('Vârstă (Scalată)')
plt.ylabel('BMI (Scalat)')
plt.tight_layout()
plt.show()



X_simple = df[['bmi']]
y = df['target']

X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_simple, y, test_size=0.2, random_state=42)

model_simple = LinearRegression()
model_simple.fit(X_train_s, y_train_s)

y_pred_s = model_simple.predict(X_test_s)

mse_simple = mean_squared_error(y_test_s, y_pred_s)
print(f"\n--- EXERCIȚIUL 7 (Simplu) - MSE: {mse_simple:.2f} ---")

plt.figure(figsize=(8, 5))
plt.scatter(X_test_s, y_test_s, color='black', alpha=0.7, label='Date reale de test')
plt.plot(X_test_s, y_pred_s, color='red', linewidth=2, label='Linia de regresie')
plt.title('Exercițiul 7: Regresie Liniară Simplă')
plt.xlabel('BMI')
plt.ylabel('Target')
plt.legend()
plt.tight_layout()
plt.show()


X_multi = df[['bmi', 'bp']]

X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(X_multi, y, test_size=0.2, random_state=42)

model_multi = LinearRegression()
model_multi.fit(X_train_m, y_train_m)

y_pred_m = model_multi.predict(X_test_m)

print("\n--- EXERCIȚIUL 7 (Multiplu) - Coeficienți ---")
print(f"Coeficient pentru BMI: {model_multi.coef_[0]:.2f}")
print(f"Coeficient pentru BP: {model_multi.coef_[1]:.2f}")
print(f"Intercept (Intersecție): {model_multi.intercept_:.2f}")

r2_multi = r2_score(y_test_m, y_pred_m)
print(f"Scor R² pe setul de testare: {r2_multi:.4f}")
