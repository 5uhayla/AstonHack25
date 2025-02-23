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

st.image("colourWheel.png", caption="This is a sample image", use_container_width=True)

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
st.write("Spring is all about warmth and vibrancy. This season's color palette includes hues like coral, peach, golden yellow, and light blues. These shades harmonize perfectly with the natural coloring of individuals who fall into this category, with warm undertones and bright features. Hair colors range from golden blonde to light brown, eyes are typically blue, green, or light brown, and skin tones are pale with peach or pink undertones. ")
show_colors("🌸 Summer", summer_colors)
st.write("Summer palettes are all about softness and coolness. Colors like soft pastels, muted blues, and lavender complement the undertones and muted features that define this season. Hair colors in this category vary from light to medium ash blonde or strawberry blonde, eyes are typically blue or green, and skin ranges from pale beige to darker beige tones. ")
show_colors("🍁 Autumn", autumn_colors)
st.write("Autumn shades include warm, rich colors like mustard, olive green, rust, and warm browns. These hues complement individuals with warm undertones and features with a pop of vibrancy. Hair colors range from golden blonde to medium brown, eyes are typically green, blue-green, hazel, or light brown, and skin can vary from ivory to olive or brown tones. ")
show_colors("❄️ Winter", winter_colors)
st.write("Winter color palettes are all about boldness and contrast. Colors like navy, emerald green, and jewel tones complement the cool undertones and deep features of individuals in this season. Hair colors range from ashy white blonde to black with no red tones, eyes are typically bright blue, grey, light brown, and skin tones vary from neutral beige to soft olive or black. ")
