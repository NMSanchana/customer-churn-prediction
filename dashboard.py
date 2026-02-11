"""
Customer Churn Prediction Dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pickle
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 42px;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    try:
        with open('outputs/churn_model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('outputs/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('outputs/feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
        return model, scaler, feature_names
    except FileNotFoundError:
        st.error("⚠️ Model files not found! Run 'python churn_analysis.py' first.")
        return None, None, None

model, scaler, feature_names = load_model()

@st.cache_data
def load_data():
    try:
        df = pd.read_csv('telco_churn.csv')
        df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
        df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)
        return df
    except FileNotFoundError:
        st.error("⚠️ Dataset not found!")
        return None

df = load_data()

st.sidebar.title("📊 Navigation")
page = st.sidebar.radio("Go to", ["🏠 Home", "🔮 Predict Churn", "📈 Insights", "💡 Recommendations"])

# HOME PAGE
if page == "🏠 Home":
    st.markdown('<p class="main-header">📊 Customer Churn Prediction Dashboard</p>', unsafe_allow_html=True)
    
    st.markdown("""
    ### Welcome to the Customer Churn Analytics Platform
    
    **Features:**
    - 🔮 **Predict Churn**: Get real-time predictions
    - 📈 **Insights**: Explore data patterns
    - 💡 **Recommendations**: Strategic recommendations
    """)
    
    if df is not None:
        st.markdown("### 📊 Key Metrics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        total_customers = len(df)
        churned_customers = len(df[df['Churn'] == 'Yes'])
        churn_rate = (churned_customers / total_customers) * 100
        active_customers = total_customers - churned_customers
        
        with col1:
            st.metric("Total Customers", f"{total_customers:,}")
        with col2:
            st.metric("Active Customers", f"{active_customers:,}")
        with col3:
            st.metric("Churned Customers", f"{churned_customers:,}")
        with col4:
            st.metric("Churn Rate", f"{churn_rate:.1f}%")
        
        st.markdown("### 📊 Churn Distribution")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(df, names='Churn', title='Customer Distribution',
                        color='Churn', color_discrete_map={'Yes':'#e74c3c', 'No':'#2ecc71'})
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            contract_churn = pd.crosstab(df['Contract'], df['Churn'], normalize='index') * 100
            fig = go.Figure()
            fig.add_trace(go.Bar(name='Stayed', x=contract_churn.index, y=contract_churn['No'], 
                                marker_color='#2ecc71'))
            fig.add_trace(go.Bar(name='Churned', x=contract_churn.index, y=contract_churn['Yes'],
                                marker_color='#e74c3c'))
            fig.update_layout(title='Churn Rate by Contract Type', barmode='stack')
            st.plotly_chart(fig, use_container_width=True)

# PREDICT PAGE
elif page == "🔮 Predict Churn":
    st.markdown('<p class="main-header">🔮 Predict Customer Churn</p>', unsafe_allow_html=True)
    
    if model is None:
        st.error("⚠️ Run 'python churn_analysis.py' first!")
    else:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### 👤 Customer Info")
            gender = st.selectbox("Gender", ["Male", "Female"])
            senior_citizen = st.selectbox("Senior Citizen", ["No", "Yes"])
            partner = st.selectbox("Has Partner", ["No", "Yes"])
            dependents = st.selectbox("Has Dependents", ["No", "Yes"])
        
        with col2:
            st.markdown("### 📞 Services")
            phone_service = st.selectbox("Phone Service", ["No", "Yes"])
            multiple_lines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
            internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
            online_security = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
            online_backup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
            device_protection = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])
            tech_support = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])
            streaming_tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
            streaming_movies = st.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])
        
        with col3:
            st.markdown("### 💳 Account Info")
            tenure = st.slider("Tenure (months)", 0, 72, 12)
            contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
            paperless_billing = st.selectbox("Paperless Billing", ["No", "Yes"])
            payment_method = st.selectbox("Payment Method", 
                                         ["Electronic check", "Mailed check", 
                                          "Bank transfer (automatic)", "Credit card (automatic)"])
            monthly_charges = st.number_input("Monthly Charges ($)", 0.0, 150.0, 50.0)
            total_charges = st.number_input("Total Charges ($)", 0.0, 10000.0, 500.0)
        
        if st.button("🔮 Predict Churn Probability", type="primary"):
            input_data = pd.DataFrame({
                'gender': [gender],
                'SeniorCitizen': [1 if senior_citizen == "Yes" else 0],
                'Partner': [partner],
                'Dependents': [dependents],
                'tenure': [tenure],
                'PhoneService': [phone_service],
                'MultipleLines': [multiple_lines],
                'InternetService': [internet_service],
                'OnlineSecurity': [online_security],
                'OnlineBackup': [online_backup],
                'DeviceProtection': [device_protection],
                'TechSupport': [tech_support],
                'StreamingTV': [streaming_tv],
                'StreamingMovies': [streaming_movies],
                'Contract': [contract],
                'PaperlessBilling': [paperless_billing],
                'PaymentMethod': [payment_method],
                'MonthlyCharges': [monthly_charges],
                'TotalCharges': [total_charges]
            })
            
            label_encoder = LabelEncoder()
            binary_cols = ['gender', 'Partner', 'Dependents', 'PhoneService', 'PaperlessBilling']
            for col in binary_cols:
                input_data[col] = label_encoder.fit_transform(input_data[col])
            
            categorical_cols = ['MultipleLines', 'InternetService', 'OnlineSecurity', 'OnlineBackup',
                              'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies',
                              'Contract', 'PaymentMethod']
            
            input_data = pd.get_dummies(input_data, columns=categorical_cols, drop_first=True)
            
            for col in feature_names:
                if col not in input_data.columns:
                    input_data[col] = 0
            
            input_data = input_data[feature_names]
            input_scaled = scaler.transform(input_data)
            
            prediction = model.predict(input_scaled)[0]
            probability = model.predict_proba(input_scaled)[0]
            
            st.markdown("---")
            col1, col2 = st.columns(2)
            
            with col1:
                if prediction == 1:
                    st.error("⚠️ HIGH CHURN RISK")
                    st.markdown(f"### Churn Probability: {probability[1]*100:.1f}%")
                else:
                    st.success("✅ LOW CHURN RISK")
                    st.markdown(f"### Retention Probability: {probability[0]*100:.1f}%")
            
            with col2:
                fig = go.Figure(go.Indicator(
                    mode = "gauge+number",
                    value = probability[1] * 100,
                    title = {'text': "Churn Risk"},
                    gauge = {
                        'axis': {'range': [None, 100]},
                        'bar': {'color': "darkred" if probability[1] > 0.5 else "green"},
                        'steps': [
                            {'range': [0, 30], 'color': "lightgreen"},
                            {'range': [30, 70], 'color': "yellow"},
                            {'range': [70, 100], 'color': "lightcoral"}
                        ],
                    }
                ))
                st.plotly_chart(fig, use_container_width=True)
            
            if prediction == 1:
                st.markdown("### 💡 Retention Recommendations")
                st.markdown("""
                - **Immediate Action**: Contact within 24 hours
                - **Offer Incentive**: Loyalty discount
                - **Contract**: Encourage annual contract
                - **Payment**: Suggest automatic payment
                """)

# INSIGHTS PAGE
elif page == "📈 Insights":
    st.markdown('<p class="main-header">📈 Data Insights</p>', unsafe_allow_html=True)
    
    if df is not None:
        tab1, tab2, tab3 = st.tabs(["Contract", "Payment", "Service"])
        
        with tab1:
            st.markdown("### Contract Type Impact")
            contract_churn = pd.crosstab(df['Contract'], df['Churn'], normalize='index') * 100
            
            fig = go.Figure()
            fig.add_trace(go.Bar(name='Stayed', x=contract_churn.index, y=contract_churn['No'],
                                marker_color='#2ecc71'))
            fig.add_trace(go.Bar(name='Churned', x=contract_churn.index, y=contract_churn['Yes'],
                                marker_color='#e74c3c'))
            fig.update_layout(title='Churn Rate by Contract (%)', barmode='stack', height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            st.info(f"Month-to-month customers churn at {contract_churn.loc['Month-to-month', 'Yes']:.1f}%")
        
        with tab2:
            st.markdown("### Payment Method Impact")
            payment_churn = pd.crosstab(df['PaymentMethod'], df['Churn'], normalize='index') * 100
            
            fig = px.bar(payment_churn, y=payment_churn.index, x='Yes',
                        orientation='h', title='Churn Rate by Payment (%)',
                        color='Yes', color_continuous_scale='Reds')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            st.info(f"Electronic check users: {payment_churn.loc['Electronic check', 'Yes']:.1f}% churn")
        
        with tab3:
            st.markdown("### Internet Service Impact")
            internet_churn = pd.crosstab(df['InternetService'], df['Churn'], normalize='index') * 100
            
            fig = px.pie(values=[internet_churn.loc['Fiber optic', 'Yes'], 
                               internet_churn.loc['DSL', 'Yes'],
                               internet_churn.loc['No', 'Yes']],
                        names=['Fiber optic', 'DSL', 'No Internet'],
                        title='Churn by Internet Service')
            st.plotly_chart(fig, use_container_width=True)
            
            st.info(f"Fiber optic: {internet_churn.loc['Fiber optic', 'Yes']:.1f}% churn")

# RECOMMENDATIONS PAGE
elif page == "💡 Recommendations":
    st.markdown('<p class="main-header">💡 Strategic Recommendations</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Contract Incentives")
        st.info("""
        **Problem**: Month-to-month churn 3x higher
        
        **Solution**:
        - 15% discount for annual contracts
        - 25% discount for two-year contracts
        
        **Impact**: 20% churn reduction
        """)
        
        st.markdown("### 💳 Payment Optimization")
        st.info("""
        **Problem**: Electronic check highest churn
        
        **Solution**:
        - $5/month discount for autopay
        - Simplified setup
        
        **Impact**: 15% churn reduction
        """)
    
    with col2:
        st.markdown("### 📞 First-Year Experience")
        st.info("""
        **Problem**: New customers churn most
        
        **Solution**:
        - Dedicated onboarding
        - Monthly check-ins
        - Welcome bonus
        
        **Impact**: 18% reduction
        """)
        
        st.markdown("### 🤖 Predictive Intervention")
        st.info("""
        **Solution**:
        - Deploy ML model
        - Real-time monitoring
        - Proactive retention team
        
        **Impact**: 25% reduction
        """)
    
    if df is not None:
        st.markdown("---")
        st.markdown("### 📈 Overall Impact")
        current_churn = (len(df[df['Churn'] == 'Yes']) / len(df)) * 100
        target_churn = current_churn * 0.75
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Current Churn", f"{current_churn:.1f}%")
        with col2:
            st.metric("Target Churn", f"{target_churn:.1f}%")
        with col3:
            st.metric("Customers Saved", f"{int(len(df) * 0.25 * current_churn/100):,}")

st.sidebar.markdown("---")
st.sidebar.info("""
**Customer Churn Predictor**

Developed by: Sanchana NM

Model: Logistic Regression  
Accuracy: 80%+
""")