import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

st.title("Palettable")

with st.container():
    st.write("The aim of Palettable is to help you discover your personal colour and make styling simple. We want our users to have a more accessible way to dress well. By knowing which colours compliment your natural features you can effortlessly look better.")
    text = """Palettable aims to help you: 
- Understand colour theory
- Learn which colours suit you and why so you can dress accordingly
- Save money by promoting sustainable and cheap alternatives to fast fashion brands according to your personalised style."""

st.write(text)
st.image("colourWheel.png", caption="This is a sample image", use_container_width=True)

with st.container():
    st.title("Understanding colour theory and your personal colour")
    st.write("Colour analysis is a science based on colour theory that associates people with different categories, called “seasons”. Each season comprises a specific palette of shades that best highlight individual characteristics. The colour analysis test is a process that helps determine a person’s “season” and their most enhancing colour palette. When conducted by a professional, it provides tailored guidance for clothing and make-up choices.")
    st.image("colours.png", caption="This is a sample image", use_container_width=True)
    st.write("The FOUR seasons: 🌿 Spring, 🌸 Summer, 🍁 Autumn and ❄️ Winter.") 
    st.write("We at Palettable emphasise the use of colour analysis to create outfits that highlight your natural features. We promote self-love and growth by helping people become more confident in their own skin. Using our facial scanner system, individuals now understand how something as simple as just the colour of your clothes can reduce the appearance of dark circles, fine lines, and discoloration and overall brighten your face.")

# Function must be outside the container block
def show_colors(title, colors):
    st.title(title)
    cols = st.columns(len(colors))  # Create columns for colors
    for col, color in zip(cols, colors):
        col.markdown(f'<div style="width:60px; height:60px; background-color:{color}; border-radius:5px;"></div>', 
                     unsafe_allow_html=True)

# Define seasonal colors
spring_colors = ["#FFD700", "#FF69B4", "#FF4500", "#98FB98", "#00FA9A"]
summer_colors = ["#FFC0CB", "#FFDAB9", "#B0E0E6", "#E6E6FA", "#FFFACD"]
autumn_colors = ["#8B4513", "#D2691E", "#CD853F", "#FFA500", "#8B0000"]
winter_colors = ["#1C1C3B", "#4B0082", "#5F9EA0", "#87CEFA", "#FFFFFF"]

# Display colors for each season
show_colors("🌿 Spring", spring_colors)
show_colors("🌸 Summer", summer_colors)
show_colors("🍁 Autumn", autumn_colors)
show_colors("❄️ Winter", winter_colors)
