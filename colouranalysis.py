# Imports
import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

# Set title
st.title("Colour Analysis")

# Predefined color palettes for each season
SEASON_PALETTES = {
    "Winter": ["#1C1C3B", "#4B0082", "#5F9EA0", "#87CEFA", "#FFFFFF"],
    "Summer": ["#FFC0CB", "#FFDAB9", "#B0E0E6", "#E6E6FA", "#FFFACD"],
    "Autumn": ["#8B4513", "#D2691E", "#CD853F", "#FFA500", "#8B0000"],
    "Spring": ["#FFD700", "#FF69B4", "#FF4500", "#98FB98", "#00FA9A"]
}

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

# Function to display a color palette
def display_palette(season):
    st.subheader(f"{season} Color Palette:")
    color_palette = SEASON_PALETTES.get(season, [])
    palette_html = "".join([
        f'<div style="width: 50px; height: 50px; background-color: {color}; display: inline-block; margin-right: 5px; border-radius: 5px;"></div>'
        for color in color_palette
    ])
    st.markdown(f'<div style="display: flex;">{palette_html}</div>', unsafe_allow_html=True)

# Display Webcam Feed
camera = st.camera_input("📸 Use your webcam to capture a selfie", key = "cam_one")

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

    # Display color palette for the detected season
    display_palette(season_result)

    st.title("Sustainable Clothing Picks for You:")

    CLOTHING_RECOMMENDATIONS = {
    "Winter": [
        {"image": "https://example.com/winter-coat.jpg", "link": "https://example.com/winter-coat"},
        {"image": "https://example.com/winter-sweater.jpg", "link": "https://example.com/winter-sweater"},
        {"image": "https://example.com/winter-boots.jpg", "link": "https://example.com/winter-boots"},
        {"image": "https://example.com/winter-scarf.jpg", "link": "https://example.com/winter-scarf"},
        {"image": "https://example.com/winter-gloves.jpg", "link": "https://example.com/winter-gloves"},
        {"image": "https://example.com/winter-pants.jpg", "link": "https://example.com/winter-pants"},
    ],
    "Summer": [
        {"image": "https://example.com/summer-dress.jpg", "link": "https://example.com/summer-dress"},
        {"image": "https://example.com/summer-shorts.jpg", "link": "https://example.com/summer-shorts"},
        {"image": "https://example.com/summer-tshirt.jpg", "link": "https://example.com/summer-tshirt"},
        {"image": "https://example.com/summer-sandals.jpg", "link": "https://example.com/summer-sandals"},
        {"image": "https://example.com/summer-hat.jpg", "link": "https://example.com/summer-hat"},
        {"image": "https://example.com/summer-sunglasses.jpg", "link": "https://example.com/summer-sunglasses"},
    ],
    "Autumn": [
        {"image": "https://example.com/autumn-sweater.jpg", "link": "https://example.com/autumn-sweater"},
        {"image": "https://example.com/autumn-boots.jpg", "link": "https://example.com/autumn-boots"},
        {"image": "https://example.com/autumn-scarf.jpg", "link": "https://example.com/autumn-scarf"},
        {"image": "https://example.com/autumn-jacket.jpg", "link": "https://example.com/autumn-jacket"},
        {"image": "https://example.com/autumn-jeans.jpg", "link": "https://example.com/autumn-jeans"},
        {"image": "https://example.com/autumn-gloves.jpg", "link": "https://example.com/autumn-gloves"},
    ],
    "Spring": [
        {"image": "https://example.com/spring-cardigan.jpg", "link": "https://example.com/spring-cardigan"},
        {"image": "https://example.com/spring-dress.jpg", "link": "https://example.com/spring-dress"},
        {"image": "https://example.com/spring-sneakers.jpg", "link": "https://example.com/spring-sneakers"},
        {"image": "https://example.com/spring-hat.jpg", "link": "https://example.com/spring-hat"},
        {"image": "https://example.com/spring-pants.jpg", "link": "https://example.com/spring-pants"},
        {"image": "https://example.com/spring-blouse.jpg", "link": "https://example.com/spring-blouse"},
    ],
}

# Display clothing recommendations based on detected season
if season_result:
    st.subheader("🛍️ Recommended Clothing for Your Season:")
    clothing_items = CLOTHING_RECOMMENDATIONS.get(season_result, [])

    cols = st.columns(3)  # Arrange images in 2 rows of 3
    for index, item in enumerate(clothing_items):
        with cols[index % 3]:  # Place images in columns
            st.image(item["image"], use_container_width=True)
            st.markdown(f"[View Item]({item['link']})", unsafe_allow_html=True)