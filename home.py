# Imports
import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

# Title
st.title("Palettable")


with st.container():
    # Text
    st.write("The aim of Palettable is to help you discover your personal colour and make styling simple. We want our users to have a more accessible way to dress well. By knowing which colours compliment your natural features you can effortlessly look better.")
    text = """Palettable aims to help you: 
- Understand colour theory
- Learn which colours suit you and why so you can dress accordingly
- Save money by promoting sustainable and cheap alternatives to fast fashion brands according to your personalised style."""

st.write(text)

with st.container():
    st.title("Understanding colour theory and your personal colour")
    st.write("Color analysis is a tool you can use to determine which colors flatter you most. Based on your overall appearance and particularly the coloring of your eyes, hair and skin, you will be assigned one of twelve color seasons. Each color season comes with a color palette, specifically designed to harmonise with your natural coloring.")
    st.write("four colour types: 🌿 Spring, 🌸 Summer, 🍁 Autumn and ❄️ Winter.") 
