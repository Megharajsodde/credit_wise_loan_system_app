import streamlit as st 
import joblib 

st.title("credit wise loan system")

st.button("btn1",type="primary",key="btn1",width=200)
st.button("btn2",type="secondary", key="btn2",width=200)

model = joblib.load("model.pkl")

st.markdown("""
# heading1
## heading2
### heding3
""")

st.markdown("""
<div>
<h1>this is a html</h1>
<img src="https://picsum.photos/300/200" alt="Sample Image" width="300">
</div>
""",unsafe_allow_html=True)

