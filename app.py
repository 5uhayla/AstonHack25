# Imports
import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans
import importlib

# Changing page details
st.set_page_config(
    # Changing Title of page
    page_title="My Streamlit App",
    # Changing favicon
    page_icon="palette.png"
)

# Changing page details
st.set_page_config(
    # Changing Title of page
    page_title="Palettable",
    # Changing favicon
    page_icon="palette.png"
)



# Nav bar
# Initialize session state for page selection
# If page hasn't been selected, default to home page
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar navigation
# Set name to Navigation
st.sidebar.title("Navigation")
# If home, set state to homepage
if st.sidebar.button("Home"):
    st.session_state.page = "Home"
# If colour analysis, set state to that page
if st.sidebar.button("Colour Analysis"):
    st.session_state.page = "Colour Analysis"
# If wardrobe, set state to that page
if st.sidebar.button("Wardrobe Collection"):
    st.session_state.page = "Wardrobe Collection"

# Page routing with imports for external pages
# If home, open homepage
if st.session_state.page == "Home":
    import home
    # Reload the module to refresh content
    importlib.reload(home)  
# If colour analysis, go to that page
elif st.session_state.page == "Colour Analysis":
    import colouranalysis
    # Reload the module to refresh content
    importlib.reload(colouranalysis)  
# If wardrobe, go to that page
elif st.session_state.page == "Wardrobe Collection":
    import wardrobe
    # Reload the module to refresh content
    importlib.reload(wardrobe) 
