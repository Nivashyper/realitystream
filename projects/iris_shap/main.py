import sys

try:
    import matplotlib.pyplot as plt
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    import shap
except ModuleNotFoundError as e:
    missing = e.name
    sys.exit(f"Required package '{missing}' is not installed.")

# Load data
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# SHAP explanations
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)

# Summary plot for class 0
shap.summary_plot(shap_values[0], X_test, feature_names=load_iris().feature_names, show=False)
plt.tight_layout()
plt.savefig("shap_summary.png")
print("Saved shap_summary.png")
