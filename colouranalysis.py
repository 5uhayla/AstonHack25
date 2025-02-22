import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

def run_page1():
    
	
    st.title("Page 1")
    st.write("RAAAThis is colour analysis content!")
	# Function to extract dominant colors
def extract_colors(image, k=5):
    img = np.array(image)  # Convert image to numpy array
    img = img.reshape(-1, 3)  # Flatten to 2D array
    kmeans = KMeans(n_clusters=k, random_state=42).fit(img)  # KMeans clustering
    return kmeans.cluster_centers_.astype(int)  # Get cluster centers (dominant colors)

# Display Webcam Feed
camera = st.camera_input("📸 Use your webcam to capture a selfie")

if camera:
    # Read the image from webcam input
    img = Image.open(camera)
    st.image(img, caption="Captured Image", use_container_width=True)

    # Analyze the dominant colors
    with st.spinner("Analyzing Colors..."):
        colors = extract_colors(img)

    st.subheader("Your Dominant Colors:")
    for color in colors:
        st.markdown(
            f'<div style="width: 100px; height: 50px; background-color: rgb({color[0]}, {color[1]}, {color[2]}); border-radius: 10px; margin: 5px;"></div>',
            unsafe_allow_html=True
        )

# Allow for file upload as fallback
uploaded_file = st.file_uploader("Or upload a selfie", type=["jpg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Analyzing Colors..."):
        colors = extract_colors(image)

    st.subheader("Your Dominant Colors:")
    for color in colors:
        st.markdown(
            f'<div style="width: 100px; height: 50px; background-color: rgb({color[0]}, {color[1]}, {color[2]}); border-radius: 10px; margin: 5px;"></div>',
            unsafe_allow_html=True
        )

    

# Run the page when imported
run_page1()