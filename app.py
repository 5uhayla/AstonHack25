import streamlit as st
import numpy as np
from PIL import Image
from sklearn.cluster import KMeans

# Title
st.title("🎨 AI-Powered Color Analysis")

# Upload image
uploaded_file = st.file_uploader("📸 Upload a selfie", type=["jpg", "png"])

# Function to extract dominant colors
def extract_colors(image, k=5):
    img = np.array(image)  # Convert image to numpy array
    img = img.reshape(-1, 3)  # Flatten to 2D array
    kmeans = KMeans(n_clusters=k, random_state=42).fit(img)  # KMeans clustering
    return kmeans.cluster_centers_.astype(int)  # Get cluster centers (dominant colors)

# Display image and extract colors
if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    with st.spinner("Analyzing Colors..."):
        colors = extract_colors(image)

    st.subheader("Your Dominant Colors:")
    for color in colors:
        st.markdown(
            f'<div style="width: 100px; height: 50px; background-color: rgb({color[0]}, {color[1]}, {color[2]}); border-radius: 10px; margin: 5px;"></div>',
            unsafe_allow_html=True
        )
