# 🚀 QUICK START GUIDE

Get the project running in **30 minutes to 2 hours** depending on your pace!

---

## ⏱️ Time Breakdown

- **Setup**: 10 minutes
- **Run Analysis**: 5 minutes
- **Launch Dashboard**: 5 minutes
- **Testing & Screenshots**: 15 minutes
- **Understanding & Documentation**: 30+ minutes

**Total**: 1-2 hours for complete project

---

## 📋 Prerequisites

- ✅ Python 3.8+ installed
- ✅ pip installed
- ✅ VS Code (or any code editor)
- ✅ Internet connection (for library installation)

---

## 🎯 STEP-BY-STEP GUIDE

### **STEP 1: Get the Project** (2 minutes)

#### Option A: Clone from GitHub
```bash
git clone https://github.com/YOUR_USERNAME/customer-churn-prediction.git
cd customer-churn-prediction
```

#### Option B: Manual Setup
1. Create folder: `customer_churn_project`
2. Copy all Python files into it
3. Open folder in VS Code

---

### **STEP 2: Install Libraries** (5 minutes)

Open terminal in VS Code (Ctrl + `) and run:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost streamlit plotly --break-system-packages
```

Wait for installation to complete.

**Verify installation:**
```bash
pip list | grep pandas
```

You should see `pandas`, `numpy`, `scikit-learn`, etc.

---

### **STEP 3: Get Dataset** (3 minutes)

#### Quick Method: Generate Sample Data
```bash
python generate_sample_data.py
```

#### Better Method: Download Real Data
See `GET_DATASET.md` for detailed instructions.

**Verify dataset:**
```bash
python -c "import pandas as pd; df = pd.read_csv('telco_churn.csv'); print(f'✅ {df.shape[0]} rows loaded')"
```

---

### **STEP 4: Run Analysis** (5 minutes)
```bash
python churn_analysis.py
```

**What happens:**
- Loads 7,043 customer records
- Cleans and processes data
- Trains 3 ML models
- Generates 4 visualizations
- Saves trained model
- Prints business insights

**Expected output:**
```
============================================================
CUSTOMER CHURN PREDICTION ANALYSIS
============================================================

[STEP 1] Loading dataset...
✓ Dataset loaded successfully!
  - Rows: 7,043
  - Columns: 21

...

✓ Best Model: Logistic Regression - Accuracy: 80.48%

...

ANALYSIS COMPLETE! ✨
```

**Check outputs:**
```bash
ls outputs/
```

You should see:
- `churn_analysis.png`
- `confusion_matrix.png`
- `roc_curves.png`
- `feature_importance.png`
- `churn_model.pkl`
- `scaler.pkl`
- `feature_names.pkl`

---

### **STEP 5: Launch Dashboard** (2 minutes)
```bash
streamlit run dashboard.py
```

**Browser opens automatically** at `http://localhost:8501`

If not, manually open browser and go to that URL.

---

### **STEP 6: Explore Dashboard** (15 minutes)

#### Page 1: Home (🏠)
- View key metrics
- See churn distribution
- Contract type analysis

#### Page 2: Predict Churn (🔮)

**Test Case 1: HIGH RISK Customer**
```
Gender: Female
Senior Citizen: No
Partner: No
Dependents: No
Tenure: 3 months
Contract: Month-to-month
Payment: Electronic check
Monthly Charges: $85
```
Click "Predict" → Should show **HIGH CHURN RISK (70-80%)**

**Test Case 2: LOW RISK Customer**
```
Gender: Male
Senior Citizen: No
Partner: Yes
Dependents: Yes
Tenure: 50 months
Contract: Two year
Payment: Credit card (automatic)
Monthly Charges: $45
```
Click "Predict" → Should show **LOW CHURN RISK (10-20%)**

#### Page 3: Insights (📈)
- Explore all 3 tabs
- View interactive charts
- Read key findings

#### Page 4: Recommendations (💡)
- Read 6 strategic recommendations
- View expected impact metrics

---

### **STEP 7: Take Screenshots** (10 minutes)

Capture these:

1. **VS Code Terminal**: Analysis complete output
2. **Dashboard Home**: With all metrics
3. **Prediction - High Risk**: Red gauge showing high probability
4. **Prediction - Low Risk**: Green gauge showing low probability
5. **Insights Page**: All 3 tabs
6. **Visualizations**: Open PNG files in VS Code
   - `outputs/churn_analysis.png`
   - `outputs/feature_importance.png`
   - `outputs/roc_curves.png`

**Save screenshots to**: `screenshots/` folder

---

### **STEP 8: Stop Dashboard** (1 second)

When done exploring:
- Go back to VS Code terminal
- Press `Ctrl + C`
- Dashboard stops

---

## 🎯 Quick Commands Reference
```bash
# Install libraries
pip install pandas numpy matplotlib seaborn scikit-learn xgboost streamlit plotly --break-system-packages

# Generate sample data
python generate_sample_data.py

# Run analysis
python churn_analysis.py

# Launch dashboard
streamlit run dashboard.py

# Stop dashboard
Ctrl + C

# Check Python version
python --version

# List installed packages
pip list

# Test dataset
python -c "import pandas as pd; df = pd.read_csv('telco_churn.csv'); print(df.shape)"
```

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] All libraries installed
- [ ] Dataset obtained (`telco_churn.csv`)
- [ ] `python churn_analysis.py` runs successfully
- [ ] `outputs/` folder created with 7 files
- [ ] `streamlit run dashboard.py` launches
- [ ] Dashboard opens in browser
- [ ] Tested high-risk prediction
- [ ] Tested low-risk prediction
- [ ] Explored all 4 pages
- [ ] Took screenshots
- [ ] Can explain what project does

---

## 📊 Expected Results

### Analysis Output
```
Model Performance:
- Logistic Regression: 80.5% accuracy
- Random Forest: 78.9% accuracy
- XGBoost: 79.8% accuracy

Top Churn Predictors:
1. Contract Type (Month-to-month)
2. Payment Method (Electronic check)
3. Tenure (< 12 months)
4. Internet Service (Fiber optic)
5. Monthly Charges

Business Impact:
- Current churn: 26.5%
- Target churn: 19.9%
- Customers saved: 469
```

### Dashboard Features
- ✅ Real-time churn prediction
- ✅ Interactive visualizations
- ✅ Business recommendations
- ✅ Feature importance analysis

---

## ❓ Troubleshooting

### "Module not found"
```bash
pip install MODULE_NAME --break-system-packages
```

### "File not found: telco_churn.csv"
```bash
python generate_sample_data.py
```

### "Port 8501 already in use"
```bash
streamlit run dashboard.py --server.port 8502
```

### Dashboard won't open
- Manually go to: `http://localhost:8501`
- Check terminal for errors
- Try different port

### Analysis takes too long
- Normal! It trains 3 models
- Should complete in 2-5 minutes
- Don't interrupt

---

## 🎓 Understanding the Project

### What does churn_analysis.py do?
1. Loads customer data
2. Cleans missing values
3. Engineers new features
4. Splits train/test sets
5. Trains 3 ML models
6. Compares performance
7. Generates visualizations
8. Saves best model
9. Provides business insights

### What does dashboard.py do?
1. Creates web interface
2. Loads trained model
3. Accepts user input
4. Makes predictions
5. Shows visualizations
6. Displays recommendations

### What problem does it solve?
- **Business Problem**: Companies lose customers (churn)
- **Solution**: Predict who will leave before they do
- **Impact**: Proactive retention, save revenue

---

## 🚀 Next Steps

After completing the quick start:

1. **Documentation**:
   - Read `README.md` fully
   - Review code comments
   - Understand each function

2. **Customization**:
   - Try different model parameters
   - Add more visualizations
   - Experiment with features

3. **Portfolio**:
   - Push to GitHub
   - Update resume
   - Practice explanation

4. **Enhancement**:
   - Add more models
   - Improve accuracy
   - Deploy to cloud

---

## 💡 Interview Prep

Be ready to answer:

**"Walk me through this project"**
> "I built a churn prediction system that helps telecoms identify at-risk customers. I analyzed 7,000+ records, engineered features like tenure groups, trained 3 ML models with Logistic Regression performing best at 80% accuracy. I identified that month-to-month contracts and electronic check payments were the biggest churn drivers. Finally, I deployed an interactive Streamlit dashboard where you can input customer data and get real-time churn predictions with recommendations."

**"What was challenging?"**
> "Handling class imbalance, feature engineering for categorical variables, and translating ML metrics into actionable business recommendations."

**"What would you improve?"**
> "Add SHAP values for explainability, implement cost-benefit analysis, deploy to AWS, and add A/B testing capabilities."

---

## 🎉 Congratulations!

You now have:
- ✅ Working ML pipeline
- ✅ Interactive dashboard
- ✅ Beautiful visualizations
- ✅ Business recommendations
- ✅ Portfolio-ready project

**Time to update your resume and start applying! 🚀**

---

**Questions?** Check `README.md` for detailed documentation.

**Need help?** Open an issue on GitHub.

**Good luck! 💪**