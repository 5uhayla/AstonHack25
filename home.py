# Imports
import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

# Title
st.title("Palettable")

# Text
st.write("Hi!")
# Display image
st.image("paint.png", caption="Image of paint", width=300)



with st.container():
    # Text
    text1 = """We are Palettable, a toolkit designed to help make dressing well more accessible, motivational and inspirational to people of all fashion interests: from absolute novices to industry professionals."""
    text2 = """We want to help you discover your personal colour and make styling simple. By knowing which colours compliment your natural features you can effortlessly look better."""
    text3 = """Palettable aims to help you: 
- Understand colour theory
- Learn which colours suit you and why so you can dress accordingly
- Save money by promoting sustainable and cheap alternatives to fast fashion brands according to your personalised style."""

st.write(text1)
st.write(text2)
st.write(text3)

# Column and emoji for pizazz
# First column
with col1:
    st.image("https://cdn.jsdelivr.net/npm/bootstrap-icons/font/icons/palette.svg", width=50)
    st.subheader("Understand colour theory")
    st.write("Learn which colours suit you and why so you can dress accordingly.")

# Second column
with col2:
    st.image("https://cdn.jsdelivr.net/npm/bootstrap-icons/font/icons/person-check.svg", width=50)
    st.subheader("Personalized Style")
    st.write("Save money by promoting sustainable and cheap alternatives to fast fashion brands according to your personalised style.")

# Third column
with col3:
    st.image("https://cdn.jsdelivr.net/npm/bootstrap-icons/font/icons/currency-dollar.svg", width=50)
    st.subheader("Save Money")
    st.write("Learn how to save money by making more conscious and sustainable fashion choices.")


with st.container():
    st.title("Understanding colour theory and your personal colour")
    st.write("Color analysis is a tool you can use to determine which colors flatter you most. Based on your overall appearance and particularly the coloring of your eyes, hair and skin, you will be assigned one of twelve color seasons. Each color season comes with a color palette, specifically designed to harmonise with your natural coloring.")
    st.write("four colour types: 🌿 Spring, 🌸 Summer, 🍁 Autumn and ❄️ Winter.") 
