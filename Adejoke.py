#import pandas as pd
#import numpy as np
#cities = [ "London", "stockholm", "Paris","Uppsala"]
#for city in cities:
    #print(city)

import streamlit as st
st.title("Welcome to superb Adejoke's coding life")
st.header("The journey to great coding")
st.subheader("Late night practice and coding ")
st. text("Adejoke started this journey with faith and no skills")
st.markdown("### She is finishing strong")
st.markdown("#### Few weeks to go")
st.success("Congratulations!!! you finished strong")
st.info("Always reach out to Demi and send him daily voice notes as needed. Always beat Liverpool and Chealsea")
st.warning("Listen to your instructor")
st.error("Do well to avoid errors while coding")
st.balloons()
st.snow()
exp = ZeroDivisionError("Trying to divide by Zero")
st.exception(exp)

from PIL import Image
img = Image.open("C:/Users/DELL 7240/OneDrive/Documents/GMC PRACTICALS/Untitled design (1).jpeg")
st.image(img, caption = "World Malaria Day", width = 500)
if st.checkbox("Show/Hide"):
    #display the text if the checkpoint returns True value
    st.text("Showing the widget")

#first argument is the title of the radio button
#second argument is the option for the radio button
status = st.radio("Select Gender:", ("Male", "Female"))

#conditional statement
#Male if Male is select else female
if (status == "Male"):
    st.success("Male")
else:
    st.success("Female")

#Selection box
#first argument take the selection box
Hobby = st.selectbox("Hobbies:", 
                         ["Dancing", "Reading", "Sports"])
#write the hobby
st.write("Your hobby is :", Hobby)

#multi select box
#first argument takes the box titile
Hobbies = st.multiselect("Hobbies :",
                         ["Dancing", "Swimming", "Singing", "Reading"])
st.write("You selected:", len(Hobbies), Hobbies)

#button
st.button("Click me for no reason")
if st.button("About"):
    st.text("Welcome to world of greatness")

#text input
name = st.text_input("Enter your name", "Type here ...")

#display the name when the submit button is clicked
if st.button("Submit"):
    result = st.title()
    st.success(result)

#slider
#first argument takes the title of the slider
#second argument takes the starting of the slider
level = st.slider("Select the level", 1,5)
st.text("Selected: {}".format(level))





