import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

st.title("Colour Analysis & Seasonal Palette")

# Function to extract dominant colors
def extract_colors(image, k=5):
    img = np.array(image)
    img = img.reshape(-1, 3)
    kmeans = KMeans(n_clusters=k, random_state=42).fit(img)
    return kmeans.cluster_centers_.astype(int)

# Function to determine if a color is warm or cool
def classify_season(dominant_colors, vein_color, hair_color):
    warm_colors = 0
    cool_colors = 0

    for color in dominant_colors:
        r, g, b = color
        if (r > b and g > b) or (r > 180 and g > 100):  # More red/yellow = warm
            warm_colors += 1
        else:
            cool_colors += 1

    # Classify season based on colors
    if warm_colors > cool_colors:
        if vein_color == "Green" or hair_color in ["Brown", "Red"]:
            return "Autumn"
        return "Spring"
    else:
        if vein_color == "Blue" or hair_color in ["Black", "Blonde"]:
            return "Winter"
        return "Summer"

# Display Webcam Feed
camera = st.camera_input("📸 Use your webcam to capture a selfie")

color_data = []
if camera:
    img = Image.open(camera)
    st.image(img, caption="Captured Image", use_container_width=True)

    with st.spinner("Analyzing Colors..."):
        colors = extract_colors(img)

    st.subheader("Your Dominant Colors:")
    for color in colors:
        rgb_string = f"rgb({color[0]}, {color[1]}, {color[2]})"
        color_data.append(color)
        st.markdown(
            f'<div style="width: 100px; height: 50px; background-color: {rgb_string}; border-radius: 10px; margin: 5px;"></div>',
            unsafe_allow_html=True
        )

# File Upload as Fallback
uploaded_file = st.file_uploader("Or upload a selfie", type=["jpg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Analyzing Colors..."):
        colors = extract_colors(image)

    st.subheader("Your Dominant Colors:")
    for color in colors:
        rgb_string = f"rgb({color[0]}, {color[1]}, {color[2]})"
        color_data.append(color)
        st.markdown(
            f'<div style="width: 100px; height: 50px; background-color: {rgb_string}; border-radius: 10px; margin: 5px;"></div>',
            unsafe_allow_html=True
        )

# Quiz Section
st.subheader("Answer a few questions:")
vein_color = st.radio("What color are your veins?", ["Blue", "Green", "Both"])
hair_color = st.radio("What is your natural hair color?", ["Black", "Brown", "Blonde", "Red", "Other"])

# Generate Season Based on Inputs
if st.button("Get Your Seasonal Color Palette"):
    with st.spinner("Determining your season..."):
        season_result = classify_season(color_data, vein_color, hair_color)

    st.subheader("Your Season:")
    st.write(f"🌸 **{season_result}**")
