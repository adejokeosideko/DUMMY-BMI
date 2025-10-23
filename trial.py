import streamlit as st
#give title to the project
st.title("welcome to BMI calculator")
#take weight input in kgs
weight = st.number_input("Enter your weight (in kgs)")
#take height input
#use radio button
status = st.radio("Select your height format:",("cms", "meters", "feet"))

#take height in centimeters
if (status == "cms"):
    height = st.number_input("Centimeters")

    try:
        bmi = weight/((height/100)**2)
    except:
        st.text("Enter some value of height")

#height in meters
elif(status == "meters"):
    height = st.number_input("Meters")

    try:
        bmi = weight /(height **2)
    except:
        st.text("Enter some value of height")

#height in feet
else:
    height = st.number_input("Feet")
    # 1 meter = 0.3048
    try:
        bmi = weight/(((height*0.3048))**2)
    except:
        st.text("Enter some value of height")


#check if button for BMI calculator is pressed
if (st.button("Calculate BMI")):

    #print the BMI index
    st.text("Your BMI Index is {}.".format(bmi))
    #define BMI
    if (bmi < 16):
        st.error("Your are extremely underweight")

    elif(bmi >= 16 and bmi < 18.5):
        st.warning("You are underweight")

    elif(bmi >= 18.5 and bmi < 25):
        st.success("Cpngratulations!!! Your are Healthy")

    elif (bmi >= 25 and bmi < 30):
        st.warning("You are overweight")
        
    elif(bmi>= 30):
        st.error("You are extremely overeight")