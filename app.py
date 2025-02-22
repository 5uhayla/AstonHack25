import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans

# Title
st.title("🎨 AI-Powered Color Analysis")


# Sidebar with buttons 
st.sidebar.title("Navigation")

# Buttons for selecting the page
home_button = st.sidebar.button('Home')
colour_button = st.sidebar.button('Colour Analysis')
wardrobe_button = st.sidebar.button('Wardrobe Collection')

page = 'Home'
currentButton = home_button

# Determine which button was pressed
while home_button and not :
    page = 'Home'

while colour_button:
    page = 'Colour Analysis'
while wardrobe_button:
    page = 'Wardrobe Collection'

# Run different Python files based on the selected page
if page == 'Home':
    # Import colouranalysis.py content
    import home

elif page == 'Colour Analysis':
    # Import colouranalysis.py content
    import colouranalysis

elif page == 'Wardrobe Collection':
    # Import wardrobe.py content
    import wardrobe

