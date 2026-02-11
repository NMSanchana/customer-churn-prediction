"""
Customer Churn Analysis & Prediction
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score, roc_curve
import pickle
import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*60)
print("CUSTOMER CHURN PREDICTION ANALYSIS")
print("="*60)

# STEP 1: LOAD DATA
print("\n[STEP 1] Loading dataset...")

try:
    df = pd.read_csv('telco_churn.csv')
    print(f"✓ Dataset loaded successfully!")
    print(f"  - Rows: {df.shape[0]:,}")
    print(f"  - Columns: {df.shape[1]}")
except FileNotFoundError:
    print("\n❌ ERROR: 'telco_churn.csv' not found!")
    print("\nGenerating sample data...")
    import os
    os.system('python generate_sample_data.py')
    df = pd.read_csv('telco_churn.csv')

print("\n[DATA OVERVIEW]")
print(df.head())
print("\n[CHURN DISTRIBUTION]")
print(df['Churn'].value_counts())
churn_rate = (df['Churn'].value_counts()['Yes'] / len(df)) * 100
print(f"\nChurn Rate: {churn_rate:.2f}%")

# STEP 2: CLEAN DATA
print("\n[STEP 2] Cleaning data...")

df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)
df = df.drop('customerID', axis=1)

print("✓ Data cleaned!")

# STEP 3: FEATURE ENGINEERING
print("\n[STEP 3] Engineering features...")

df['tenure_group'] = pd.cut(df['tenure'], bins=[0, 12, 24, 48, 72], 
                             labels=['0-1 Year', '1-2 Years', '2-4 Years', '4-6 Years'])
df['monthly_charges_group'] = pd.cut(df['MonthlyCharges'], bins=[0, 35, 65, 100, 150],
                                      labels=['Low', 'Medium', 'High', 'Very High'])

print("✓ Features engineered!")

# STEP 4: EDA
print("\n[STEP 4] Performing exploratory analysis...")

import os
os.makedirs('outputs', exist_ok=True)

fig, axes = plt.subplots(2, 2, figsize=(15, 12))

contract_churn = pd.crosstab(df['Contract'], df['Churn'], normalize='index') * 100
contract_churn.plot(kind='bar', ax=axes[0, 0], color=['#2ecc71', '#e74c3c'])
axes[0, 0].set_title('Churn Rate by Contract Type', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('Contract Type')
axes[0, 0].set_ylabel('Percentage (%)')
axes[0, 0].legend(['Stayed', 'Churned'])
axes[0, 0].tick_params(axis='x', rotation=45)

internet_churn = pd.crosstab(df['InternetService'], df['Churn'], normalize='index') * 100
internet_churn.plot(kind='bar', ax=axes[0, 1], color=['#2ecc71', '#e74c3c'])
axes[0, 1].set_title('Churn Rate by Internet Service', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('Internet Service Type')
axes[0, 1].set_ylabel('Percentage (%)')
axes[0, 1].legend(['Stayed', 'Churned'])
axes[0, 1].tick_params(axis='x', rotation=45)

payment_churn = pd.crosstab(df['PaymentMethod'], df['Churn'], normalize='index') * 100
payment_churn.plot(kind='bar', ax=axes[1, 0], color=['#2ecc71', '#e74c3c'])
axes[1, 0].set_title('Churn Rate by Payment Method', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Payment Method')
axes[1, 0].set_ylabel('Percentage (%)')
axes[1, 0].legend(['Stayed', 'Churned'])
axes[1, 0].tick_params(axis='x', rotation=15)

tenure_churn = pd.crosstab(df['tenure_group'], df['Churn'], normalize='index') * 100
tenure_churn.plot(kind='bar', ax=axes[1, 1], color=['#2ecc71', '#e74c3c'])
axes[1, 1].set_title('Churn Rate by Tenure', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('Tenure Group')
axes[1, 1].set_ylabel('Percentage (%)')
axes[1, 1].legend(['Stayed', 'Churned'])
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('outputs/churn_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/churn_analysis.png")
plt.close()

# STEP 5: PREPROCESSING
print("\n[STEP 5] Preprocessing data for machine learning...")

df_ml = df.copy()

binary_cols = ['gender', 'Partner', 'Dependents', 'PhoneService', 'PaperlessBilling', 'Churn']
label_encoder = LabelEncoder()
for col in binary_cols:
    df_ml[col] = label_encoder.fit_transform(df_ml[col])

categorical_cols = ['MultipleLines', 'InternetService', 'OnlineSecurity', 'OnlineBackup',
                   'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies',
                   'Contract', 'PaymentMethod']

df_ml = pd.get_dummies(df_ml, columns=categorical_cols, drop_first=True)
df_ml = df_ml.drop(['tenure_group', 'monthly_charges_group'], axis=1)

X = df_ml.drop('Churn', axis=1)
y = df_ml['Churn']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("✓ Data preprocessed!")
print(f"  - Training samples: {X_train.shape[0]:,}")
print(f"  - Testing samples: {X_test.shape[0]:,}")
print(f"  - Features: {X_train.shape[1]}")

# STEP 6: TRAIN MODELS
print("\n[STEP 6] Training machine learning models...")

models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'XGBoost': XGBClassifier(eval_metric='logloss', random_state=42)
}

results = {}

for name, model in models.items():
    print(f"\n  Training {name}...")
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, model.predict_proba(X_test_scaled)[:, 1])
    results[name] = {'accuracy': accuracy, 'roc_auc': roc_auc, 'model': model, 'predictions': y_pred}
    print(f"  ✓ {name} - Accuracy: {accuracy*100:.2f}%, ROC-AUC: {roc_auc:.3f}")

best_model_name = max(results, key=lambda x: results[x]['accuracy'])
best_model = results[best_model_name]['model']

print(f"\n✓ Best Model: {best_model_name}")

# STEP 7: EVALUATION
print("\n[STEP 7] Evaluating best model...")

plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, results[best_model_name]['predictions'])
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True)
plt.title(f'Confusion Matrix - {best_model_name}', fontsize=14, fontweight='bold')
plt.ylabel('Actual')
plt.xlabel('Predicted')
plt.savefig('outputs/confusion_matrix.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/confusion_matrix.png")
plt.close()

plt.figure(figsize=(10, 8))
for name, result in results.items():
    y_pred_proba = result['model'].predict_proba(X_test_scaled)[:, 1]
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    plt.plot(fpr, tpr, label=f"{name} (AUC = {result['roc_auc']:.3f})", linewidth=2)

plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier')
plt.xlabel('False Positive Rate', fontsize=12)
plt.ylabel('True Positive Rate', fontsize=12)
plt.title('ROC Curves - Model Comparison', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(alpha=0.3)
plt.savefig('outputs/roc_curves.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/roc_curves.png")
plt.close()

print("\n[CLASSIFICATION REPORT]")
print(classification_report(y_test, results[best_model_name]['predictions'], 
                          target_names=['Stayed', 'Churned']))

# STEP 8: FEATURE IMPORTANCE
print("\n[STEP 8] Analyzing feature importance...")

if best_model_name == 'Logistic Regression':
    importance = abs(best_model.coef_[0])
elif best_model_name in ['Random Forest', 'XGBoost']:
    importance = best_model.feature_importances_

feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': importance
}).sort_values('importance', ascending=False).head(15)

plt.figure(figsize=(10, 8))
plt.barh(feature_importance['feature'], feature_importance['importance'], color='#3498db')
plt.xlabel('Importance Score', fontsize=12)
plt.ylabel('Features', fontsize=12)
plt.title('Top 15 Most Important Features', fontsize=14, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('outputs/feature_importance.png', dpi=300, bbox_inches='tight')
print("✓ Saved: outputs/feature_importance.png")
plt.close()

print("\n[TOP 10 CHURN PREDICTORS]")
for idx, row in feature_importance.head(10).iterrows():
    print(f"  {row['feature']}: {row['importance']:.4f}")

# STEP 9: SAVE MODEL
print("\n[STEP 9] Saving model...")

with open('outputs/churn_model.pkl', 'wb') as f:
    pickle.dump(best_model, f)

with open('outputs/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

with open('outputs/feature_names.pkl', 'wb') as f:
    pickle.dump(X.columns.tolist(), f)

print("✓ Saved: outputs/churn_model.pkl")
print("✓ Saved: outputs/scaler.pkl")
print("✓ Saved: outputs/feature_names.pkl")

# STEP 10: BUSINESS INSIGHTS
print("\n" + "="*60)
print("BUSINESS INSIGHTS")
print("="*60)

print("\n📊 KEY FINDINGS:")
print("\n1. CONTRACT TYPE:")
print(f"   - Month-to-month: {contract_churn.loc['Month-to-month', 'Yes']:.1f}% churn")
print(f"   - Two year: {contract_churn.loc['Two year', 'Yes']:.1f}% churn")

print("\n2. PAYMENT METHOD:")
print(f"   - Electronic check: {payment_churn.loc['Electronic check', 'Yes']:.1f}% churn")

print("\n3. INTERNET SERVICE:")
print(f"   - Fiber optic: {internet_churn.loc['Fiber optic', 'Yes']:.1f}% churn")

print("\n💡 RECOMMENDATIONS:")
print("   1. Incentivize annual/two-year contracts")
print("   2. Promote automatic payment methods")
print("   3. Focus on first-year customer experience")
print("   4. Review fiber optic pricing")
print("   5. Deploy this ML model for early warnings")

print("\n📈 EXPECTED IMPACT:")
print(f"   - Current churn rate: {churn_rate:.1f}%")
print(f"   - Target churn rate: {churn_rate * 0.75:.1f}%")
print(f"   - Customers saved: {int(len(df) * (churn_rate/100) * 0.25):,}")

print("\n" + "="*60)
print("ANALYSIS COMPLETE! ✨")
print("="*60)
print("\nNext: Run dashboard with: streamlit run dashboard.py")