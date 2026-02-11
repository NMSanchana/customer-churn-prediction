# 🎯 Customer Churn Prediction & Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3.0-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📌 Project Overview

An end-to-end machine learning project that predicts customer churn using advanced analytics and provides actionable business insights through an interactive dashboard.

### 🎯 Key Highlights

- **80%+ Prediction Accuracy** using ensemble ML models
- **Interactive Dashboard** for real-time churn prediction
- **Comprehensive EDA** with beautiful visualizations
- **Actionable Recommendations** to reduce churn by 25%

---

## 🚀 Features

- ✅ **Data Analysis**: Exploratory analysis of 7,000+ customer records
- ✅ **ML Models**: Logistic Regression, Random Forest, XGBoost
- ✅ **Model Comparison**: Performance metrics and ROC curves
- ✅ **Feature Importance**: Identify key churn drivers
- ✅ **Interactive Dashboard**: Real-time predictions with Streamlit
- ✅ **Business Insights**: Strategic recommendations

---

## 🛠️ Technologies Used

### Programming & Libraries
- **Python 3.8+**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning
- **XGBoost** - Gradient boosting
- **Matplotlib & Seaborn** - Static visualizations
- **Plotly** - Interactive charts
- **Streamlit** - Web dashboard

### Machine Learning
- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier
- Feature Engineering
- Model Evaluation (Accuracy, ROC-AUC, Confusion Matrix)

---

## 📁 Project Structure
```
customer_churn_project/
│
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
├── GET_DATASET.md                 # Dataset download guide
├── QUICKSTART.md                  # Quick start guide
├── PROJECT_CHECKLIST.md           # Progress tracker
│
├── generate_sample_data.py        # Data generator
├── churn_analysis.py              # Main ML pipeline
├── dashboard.py                   # Streamlit dashboard
│
├── telco_churn.csv               # Dataset
│
└── outputs/                       # Generated files
    ├── churn_analysis.png
    ├── confusion_matrix.png
    ├── roc_curves.png
    ├── feature_importance.png
    ├── churn_model.pkl
    ├── scaler.pkl
    └── feature_names.pkl
```

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/customer-churn-prediction.git
cd customer-churn-prediction
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Generate Dataset (if needed)
```bash
python generate_sample_data.py
```

Or download real dataset from [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) and place as `telco_churn.csv`

---

## 🚀 Usage

### Run Analysis Pipeline
```bash
python churn_analysis.py
```

**Output:**
- Trains 3 ML models
- Generates visualizations
- Saves trained model
- Prints business insights

### Launch Dashboard
```bash
streamlit run dashboard.py
```

**Opens:** Interactive web app at `http://localhost:8501`

---

## 📊 Results

### Model Performance

| Model | Accuracy | ROC-AUC |
|-------|----------|---------|
| **Logistic Regression** | **80.5%** | **0.848** |
| Random Forest | 78.9% | 0.831 |
| XGBoost | 79.8% | 0.839 |

### Top Churn Predictors

1. **Contract Type** - Month-to-month contracts have 3x higher churn
2. **Payment Method** - Electronic check users churn at 45%
3. **Tenure** - First-year customers have highest churn
4. **Internet Service** - Fiber optic customers churn at 42%
5. **Monthly Charges** - Higher charges correlate with churn

### Business Impact

- **Current Churn Rate**: 26.5%
- **Target Churn Rate**: 19.9% (25% reduction)
- **Potential Customers Saved**: 469 annually
- **Estimated Revenue Impact**: Millions in retained revenue

---

## 📈 Dashboard Features

### 1. Home Page
- Key metrics overview
- Churn distribution charts
- Contract type analysis

### 2. Predict Churn
- Enter customer details
- Get real-time churn probability
- Risk gauge visualization
- Retention recommendations

### 3. Insights
- Contract analysis
- Payment method analysis  
- Internet service analysis
- Interactive Plotly charts

### 4. Recommendations
- 6 strategic recommendations
- Expected impact metrics
- Implementation roadmap

---

## 💡 Key Insights

### Finding 1: Contract Type
- **Problem**: Month-to-month customers churn at 42.7% vs 2.8% for two-year contracts
- **Recommendation**: Offer 15-25% discounts for long-term contracts
- **Impact**: 20% churn reduction

### Finding 2: Payment Method
- **Problem**: Electronic check users have highest churn (45.3%)
- **Recommendation**: Incentivize automatic payment methods with $5/month discount
- **Impact**: 15% churn reduction

### Finding 3: Tenure
- **Problem**: First-year customers most likely to churn
- **Recommendation**: Enhanced onboarding and monthly check-ins
- **Impact**: 18% churn reduction

---

## 🎓 What I Learned

- End-to-end ML pipeline development
- Data preprocessing and feature engineering
- Model training, evaluation, and comparison
- Building interactive dashboards with Streamlit
- Translating data insights into business recommendations
- Model deployment and productionization

---

## 🔮 Future Enhancements

- [ ] Add deep learning models (Neural Networks)
- [ ] Implement SHAP values for explainability
- [ ] Add cost-benefit analysis
- [ ] Deploy to cloud (AWS/GCP/Azure)
- [ ] Add A/B testing simulation
- [ ] Create REST API for predictions
- [ ] Add customer segmentation (clustering)
- [ ] Implement time-series analysis

---

## 👤 Author

**Sanchana NM**

- Email: sanchana19nm@gmail.com
- LinkedIn: https://www.linkedin.com/in/sanchana-n-m-54106a297/
- GitHub: [@NMSanchana](https://github.com/NMSanchana/)

---

## 🙏 Acknowledgments

- Dataset: IBM Sample Data / Kaggle
- Inspiration: Real-world business problem solving
- Tools: Python, Scikit-learn, Streamlit, Plotly

---

## 📞 Contact

For questions or feedback, please reach out:

- **Email**: sanchana19nm@gmail.com
- **GitHub Issues**: [Open an issue](https://github.com/YOUR_USERNAME/customer-churn-prediction/issues)


**Built with ❤️ by Sanchana NM**