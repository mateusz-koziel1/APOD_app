import streamlit as st
import scripts
import os


st.title("Astronomy image of the day")

scripts.get_image()
title, description = scripts.get_title_desc()

st.subheader(title)
if os.path.exists("image.png"):
    st.image("image.png")
st.write(description)
