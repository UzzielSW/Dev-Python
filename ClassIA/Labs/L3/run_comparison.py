import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# 1. Load data
df = pd.read_csv("train_titanic.csv")

# 2. Cleaning
df["Age"] = df["Age"].fillna(df["Age"].mean())
if "Embarked" in df.columns:
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode().iloc[0])
df.drop(["Name", "Ticket", "Cabin"], axis=1, errors="ignore", inplace=True)

# 3. Categorical conversion
df = pd.get_dummies(df, drop_first=True)

# 4. Features and target
X = df.drop("Survived", axis=1)
y = df["Survived"]

# We will run 50 iterations with different random seeds to get a reliable average accuracy
results = {"Random Forest": [], "Logistic Regression": [], "KNN": []}

for seed in range(50):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=seed)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Random Forest
    rf = RandomForestClassifier(random_state=seed)
    rf.fit(X_train_scaled, y_train)
    results["Random Forest"].append(accuracy_score(y_test, rf.predict(X_test_scaled)))
    
    # Logistic Regression
    lr = LogisticRegression(max_iter=1000, random_state=seed)
    lr.fit(X_train_scaled, y_train)
    results["Logistic Regression"].append(accuracy_score(y_test, lr.predict(X_test_scaled)))
    
    # KNN
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train_scaled, y_train)
    results["KNN"].append(accuracy_score(y_test, knn.predict(X_test_scaled)))

print("--- Accuracy comparison over 50 random splits ---")
for model, accs in results.items():
    print(f"{model}: Mean Accuracy = {np.mean(accs):.4f} (Std: {np.std(accs):.4f}, Min: {min(accs):.4f}, Max: {max(accs):.4f})")
