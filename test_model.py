import joblib

model = joblib.load("churn_model.pkl")

print("Model loaded successfully!")

print("\nModel Type:")
print(type(model))

print("\nExpected Features:")

if hasattr(model, "feature_names_in_"):
    print(model.feature_names_in_)

else:
    print("Feature names are not available.")
    print("Number of features:", model.n_features_in_)  

print("\nModel Output Classes:")
print(model.classes_)