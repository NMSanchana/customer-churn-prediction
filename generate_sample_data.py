"""
Generate Sample Dataset (if you can't download the real dataset)
"""

import pandas as pd
import numpy as np

print("Generating sample customer churn dataset...")

np.random.seed(42)
n = 7043

data = {
    'customerID': [f'{i:04d}-XXXXX' for i in range(n)],
    'gender': np.random.choice(['Male', 'Female'], n),
    'SeniorCitizen': np.random.choice([0, 1], n, p=[0.84, 0.16]),
    'Partner': np.random.choice(['Yes', 'No'], n),
    'Dependents': np.random.choice(['Yes', 'No'], n, p=[0.3, 0.7]),
    'tenure': np.random.randint(0, 73, n),
    'PhoneService': np.random.choice(['Yes', 'No'], n, p=[0.9, 0.1]),
    'MultipleLines': np.random.choice(['Yes', 'No', 'No phone service'], n, p=[0.4, 0.5, 0.1]),
    'InternetService': np.random.choice(['DSL', 'Fiber optic', 'No'], n, p=[0.35, 0.45, 0.2]),
    'OnlineSecurity': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.28, 0.52, 0.2]),
    'OnlineBackup': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.34, 0.46, 0.2]),
    'DeviceProtection': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.34, 0.46, 0.2]),
    'TechSupport': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.29, 0.51, 0.2]),
    'StreamingTV': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.38, 0.42, 0.2]),
    'StreamingMovies': np.random.choice(['Yes', 'No', 'No internet service'], n, p=[0.39, 0.41, 0.2]),
    'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], n, p=[0.55, 0.21, 0.24]),
    'PaperlessBilling': np.random.choice(['Yes', 'No'], n, p=[0.59, 0.41]),
    'PaymentMethod': np.random.choice(
        ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'],
        n, p=[0.33, 0.23, 0.22, 0.22]
    ),
    'MonthlyCharges': np.random.uniform(18, 120, n).round(2),
}

data['TotalCharges'] = (data['tenure'] * data['MonthlyCharges'] * np.random.uniform(0.95, 1.05, n)).round(2)

churn_prob = np.zeros(n)
df_temp = pd.DataFrame(data)

churn_prob[df_temp['Contract'] == 'Month-to-month'] += 0.3
churn_prob[df_temp['Contract'] == 'One year'] += 0.1
churn_prob[df_temp['Contract'] == 'Two year'] += 0.05
churn_prob[df_temp['PaymentMethod'] == 'Electronic check'] += 0.2
churn_prob[df_temp['InternetService'] == 'Fiber optic'] += 0.15
churn_prob[df_temp['tenure'] > 48] -= 0.2
churn_prob[df_temp['tenure'] < 12] += 0.25
churn_prob = np.clip(churn_prob, 0.05, 0.7)

data['Churn'] = np.random.binomial(1, churn_prob)
data['Churn'] = ['Yes' if x == 1 else 'No' for x in data['Churn']]

df = pd.DataFrame(data)
df.to_csv('telco_churn.csv', index=False)

print(f"✅ Dataset created: telco_churn.csv")
print(f"   - Rows: {len(df):,}")
print(f"   - Columns: {len(df.columns)}")
print(f"   - Churn Rate: {(df['Churn'] == 'Yes').sum() / len(df) * 100:.1f}%")