# 📥 How to Get the Dataset

## Method 1: Generate Sample Data (EASIEST - 1 minute)

If you can't download the real dataset or want to test quickly:
```bash

python generate_sample_data.py

This creates a realistic synthetic dataset with 7,043 customer records.

✅ **Advantages:**
- Instant creation
- No download needed
- Realistic patterns
- Works offline

⚠️ **Note:** For best results and portfolio showcase, use the real dataset.

---

## Method 2: Download from GitHub (RECOMMENDED - 2 minutes)

### Step-by-Step:

1. **Open this link in your browser:**

https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv

2. **Save the file:**
   - Right-click anywhere on the page
   - Select "Save As" (or Ctrl+S / Cmd+S)
   - Save as: `telco_churn.csv`
   - Save location: Your `customer_churn_project` folder

3. **Verify:**
   - File name: `telco_churn.csv` (exactly)
   - File size: ~977 KB
   - Location: Same folder as Python scripts

✅ Done! You have the real dataset.

---

## Method 3: Download from Kaggle (Requires Account - 5 minutes)

### Step-by-Step:

1. **Go to Kaggle:**

https://www.kaggle.com/datasets/blastchar/telco-customer-churn


2. **Sign up/Login:**
   - Create free Kaggle account if needed
   - Or login with Google/Facebook

3. **Download:**
   - Click the blue "Download" button
   - A ZIP file will download

4. **Extract:**
   - Unzip the downloaded file
   - Find `WA_Fn-UseC_-Telco-Customer-Churn.csv`

5. **Rename:**
   - Rename to: `telco_churn.csv`
   - Move to your project folder

✅ Done!

---

---

## ✅ Verify Your Dataset

After downloading, verify it's correct:

### Check 1: File Name
- Must be exactly: `telco_churn.csv`
- Lowercase, with underscore
- In same folder as Python scripts

### Check 2: File Content
Open the file in a text editor or Excel. You should see:

**First line (headers):**
customerID,gender,SeniorCitizen,Partner,Dependents,tenure,PhoneService,...
**First data row:**
**First data row:**
```
7590-VHVEG,Female,0,Yes,No,1,No,No phone service,DSL,...
```

### Check 3: File Size
- Should be around 977 KB
- Should have 7,044 lines (1 header + 7,043 data rows)

### Check 4: Test in Python

Open VS Code terminal and run:
```bash
python
```

Then type:
```python
import pandas as pd
df = pd.read_csv('telco_churn.csv')
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print(df.head())
exit()
```

**Expected output:**
```
Rows: 7043, Columns: 21
   customerID  gender  SeniorCitizen  ...
0  7590-VHVEG  Female              0  ...
```

If you see this → ✅ Dataset is perfect!

---

## 📊 Dataset Information

### Overview
- **Name**: Telco Customer Churn Dataset
- **Source**: IBM Sample Data
- **Records**: 7,043 customers
- **Features**: 21 columns
- **Target**: Churn (Yes/No)

### Features Include:

**Demographics:**
- customerID, gender, SeniorCitizen, Partner, Dependents

**Services:**
- PhoneService, MultipleLines, InternetService
- OnlineSecurity, OnlineBackup, DeviceProtection
- TechSupport, StreamingTV, StreamingMovies

**Account Info:**
- tenure, Contract, PaperlessBilling
- PaymentMethod, MonthlyCharges, TotalCharges

**Target Variable:**
- Churn (Yes/No) - Whether customer left the company

---

## ❓ Troubleshooting

### Problem: "File not found" error
**Solution:**
1. Check file name is exactly `telco_churn.csv`
2. Check file is in correct folder
3. Try absolute path in code:
```python
   df = pd.read_csv('C:/path/to/telco_churn.csv')
```

### Problem: Download shows webpage instead of file
**Solution:**
- Right-click the link → "Save Link As"
- Don't left-click (opens preview)

### Problem: Can't download from any source
**Solution:**
- Use the sample data generator:
```bash
  python generate_sample_data.py
```

### Problem: File has wrong encoding
**Solution:**
- Open in Notepad/TextEdit
- Save As → Encoding: UTF-8
- Save as `telco_churn.csv`

---

## 🎯 Quick Commands

### Generate sample data:
```bash
python generate_sample_data.py
```

### Test if dataset works:
```bash
python -c "import pandas as pd; df = pd.read_csv('telco_churn.csv'); print(f'✅ Dataset OK: {df.shape[0]} rows')"
```

### View first 5 rows:
```bash
python -c "import pandas as pd; print(pd.read_csv('telco_churn.csv').head())"
```

---

## 📁 Final Folder Structure

After getting the dataset:
```
customer_churn_project/
│
├── churn_analysis.py
├── dashboard.py
├── generate_sample_data.py
├── requirements.txt
│
└── telco_churn.csv  ← YOUR DATASET HERE
```

---

**Ready to proceed?** Once you have the dataset, run:
```bash
python churn_analysis.py
```

Good luck! 🚀

