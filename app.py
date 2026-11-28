
import streamlit as st
import pandas as pd
import joblib

# PAGE CONFIG
st.set_page_config(
    page_title="CreditWise Loan System",
    page_icon="🏦",
    layout="wide"
)

#  CUSTOM CSS 
st.markdown("""
<style>
.stApp {
    background-color: #704C2E;
}
.main-title {
    background-color: #10243A;
    padding: 22px;
    border-radius: 12px;
    color: white;
    text-align: center;
    font-size: 30px;
    font-weight: bold;
}
.section-title {
    background-color: #C74028;
    padding: 12px;
    border-radius: 7px;
    color: white;
    font-size: 18px;
    font-weight: bold;
    margin-top: 15px;
    margin-bottom: 15px;
}
.stButton > button {
    background-color: #10243A;
    color: white;
    width: 100%;
    height: 48px;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


#  HEADER 
st.markdown("""
<div class="main-title">
    🏦 CREDITWISE LOAN SYSTEM
</div>
""", unsafe_allow_html=True)

st.write("")
st.caption("Machine Learning Based Loan Risk Assessment System")

# ---------------- INPUT FORM ----------------

with st.form("loan_form"):

    # APPLICANT DETAILS
    st.markdown("""
    <div class="section-title">👤 Applicant & Employment Details</div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("Age", 18, 100, 25)

    with col2:
        gender = st.selectbox("Gender", ["Male", "Female"])

    with col3:
        marital_status = st.selectbox(
            "Marital Status", ["Single", "Married"]
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        dependents = st.number_input(
            "Dependents", min_value=0, max_value=20, value=0
        )

    with col2:
        employment_status = st.selectbox(
            "Employment Status",
            ["Salaried", "Self-employed"]
        )

    with col3:
        employer_category = st.selectbox(
            "Employer Category",
            ["Private", "Government"]
        )

    education_level = st.selectbox(
        "Education Level",
        ["Graduate", "Not Graduate"]
    )

    # FINANCIAL DETAILS
    st.markdown("""
    <div class="section-title">💰 Financial Information</div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        applicant_income = st.number_input(
            "Applicant Income (₹)",
            min_value=0.0,
            value=25000.0,
            step=1000.0
        )

    with col2:
        coapplicant_income = st.number_input(
            "Coapplicant Income (₹)",
            min_value=0.0,
            value=0.0,
            step=1000.0
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        savings = st.number_input(
            "Savings (₹)",
            min_value=0.0,
            value=50000.0,
            step=1000.0
        )

    with col2:
        existing_loans = st.number_input(
            "Existing Loans",
            min_value=0,
            value=0
        )

    with col3:
        dti_ratio = st.number_input(
            "DTI Ratio",
            min_value=0.0,
            max_value=1.0,
            value=0.30,
            step=0.01
        )

    # CREDIT & LOAN DETAILS
    st.markdown("""
    <div class="section-title">📊 Credit & Loan Details</div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        credit_score = st.number_input(
            "Credit Score",
            min_value=300,
            max_value=900,
            value=650
        )

    with col2:
        loan_amount = st.number_input(
            "Loan Amount (₹)",
            min_value=0.0,
            value=100000.0,
            step=5000.0
        )

    col1, col2 = st.columns(2)

    with col1:
        loan_term = st.number_input(
            "Loan Term (Months)",
            min_value=1,
            value=60
        )

    with col2:
        loan_purpose = st.selectbox(
            "Loan Purpose",
            ["Personal", "Car", "Business"]
        )

    collateral_value = st.number_input(
        "Collateral Value (₹)",
        min_value=0.0,
        value=0.0,
        step=5000.0
    )

    # PROPERTY DETAILS
    st.markdown("""
    <div class="section-title">🏠 Property Details</div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        property_area = st.selectbox(
            "Property Area",
            ["Urban", "Semiurban", "Rural"]
        )

    # PREDICTION BUTTON
    st.write("")
    submit = st.form_submit_button(
        "🔍 ASSESS LOAN APPLICATION",
        use_container_width=True
    )

st.write("Encoder type:", type(encode))
st.write("Encoder:", encode)

#  LOAD MODEL 
# cache applay only on the fnx load ml model only once, avoids loading model again on every streamlit 
# improve overall performance of the applicaiton 
@st.cache_resource 
def load_model():
    return joblib.load("model.pkl")

@st.cache_resource
def load_encode():
    return joblib.load("encode.pkl")

@st.cache_resource
def load_scale():
    return joblib.load("scaling.pkl")

try:
    model=load_model()
    encode = load_encode()
    scale=load_scale()
except Exception as e:
    st.error(f"Unable to load model {e}")
    st.stop()

st.write("Encoder type:", type(encode))
st.write("Encoder:", encode)

# PREDICTION

if submit:
    user_ip = pd.DataFrame([{
        "Applicant_Income":applicant_income,
        "Coapplicant_Income": coapplicant_income,
        "Employement_status": employment_status,
        "Age": age,
        "Marital_Status": marital_status,
        "Dependents": dependents,
        "Credit_Score": credit_score,
        "Existing_Loans": existing_loans,
        "DTI_Ratio": dti_ratio,
        "Savings": savings,
        "Collateral_Value": collateral_value,
        "Loan_Amount": loan_amount,
        "Loan_Term": loan_term,
        "Loan_Purpose": loan_purpose,
        "Property_Area": property_area,
        "Education_Level": education_level,
        "Gender": gender,
        "Employer_Category": employer_category
    }])

    # encoding 
    try:
     
        categorical_data = user_ip.select_dtypes(include="str").columns
        numarical_data = user_ip.select_dtypes(include="number").columns
        user_ip[categorical_data] = encode.transform(user_ip[categorical_data])
        
        scaled_ip = scale.transform(user_ip[numarical_data])

        prediction = model.predict(scaled_ip) 
    except Exception as e: 
        st.error(f"Error occured {e}")
        st.stop()