import streamlit as st
import joblib
import numpy

df = joblib.load("laptop_data")
reg_model = joblib.load("reg_model")

st.title("Laptop Price Predictor App")
st.caption("Please provide the specification as asked below and click on PREDICT PRICE")
st.caption("This ML model is based on 1200 odd laptops only, so mihgt not get the most accurate predictions")
st.divider()

c1, c2, c8 = st.columns(3)
with c1:
    company = st.selectbox("Manufacturer of the laptop",df['Company'].unique(),index=4)
with c2:
    typename = st.selectbox("Type of the laptop",df['TypeName'].unique(),index=1)
with c8:
    cpu = st.selectbox("Processor of the laptop",df['Cpu'].unique(),index=0) 
c9, c10 = st.columns(2)
with c9:
    ram = st.pills("RAM Size(in GB)",[4,8,12,16,24,32,64,128],selection_mode="single",default=8)
with c10:
    weight = st.slider("Weight of the laptop(in kg)",min_value=0.7,max_value=5.0,step=0.1,value=2.0)
c3, c4 = st.columns(2)
with c3:
    gpu = st.radio("Graphics Card on the laptop",df['Gpu'].unique(),index=1)
with c4:
    os = st.radio("Operating System on the laptop",df['OpSys'].unique(),index=2)
c5, c6, c7 = st. columns(3)
with c5:
    touchscreen = st.radio("Does the laptop have touchscreen?",["Yes","No"],index=1,horizontal=True)
with c6:
    ips = st.radio("Does the laptop have an IPS display?",["Yes","No"],index=1,horizontal=True)
with c7:
    cpu_speed = st.number_input("Clock Speed of CPU(in GHz)",min_value=0.9,max_value=3.6,step=0.1,value=2.5)
c11, c12 = st.columns(2)
with c11:
    hdd = st.pills("Amount of HDD Storage (in GB),Select 0 if only SSD exists",[0,500,1000,2000,4000],default=0)
with c12:
    hdd = st.pills("Amount of SSD Storage (in GB),Select 0 if only HDD exists",[0,8,16,250,500,2000],default=500)
c13, c14 = st.columns(2)
with c13:
    screen_size = st.slider("Screen Size(measured diagonally,in inches)",min_value=9.5,max_value=18.5,step=0.1,value=15.6)
with c14:
   screen_resolution = st.selectbox("Screen Resolution",[
        "3840x2160","3200x1800","2880x1800","2736x1824","2560x1600","2560x1440","2400x1600","2304x1440",
        "2256x1504","2160x1440","1920x1200","1920x1080","1600x900","1440x900","1366x768"],index=11)
st.divider()
if st.button("PREDICT PRICE"):
    if touchscreen == "Yes":
        touchscreen = 1
    else:
        touchscreen = 0
    if ips == "Yes":
        ips = 1
    else:
        ips = 0
    X_res = int(screen_resolution.split('x')[0])
    Y_res = int(screen_resolution.split('x')[1])
    ppi = (X_res**2+Y_res**2)**0.5/screen_size
    query = np.array([[company, typename, cpu, ram, gpu, os, weight, touchscreen, ips, cpu_speed, hdd, ssd, ppi]])
    op = reg_model.predict(query)

    st.subheader(f"The price of the laptop with the above mentioned specification is ₹{int(round(op[0],-2))}.")
