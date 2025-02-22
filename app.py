import streamlit as st
import numpy as np
import cv2
from PIL import Image
from sklearn.cluster import KMeans
import importlib

# Initialize session state for page selection
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar navigation
st.sidebar.title("Navigation")
if st.sidebar.button("Home"):
    st.session_state.page = "Home"
if st.sidebar.button("Colour Analysis"):
    st.session_state.page = "Colour Analysis"
if st.sidebar.button("Wardrobe Collection"):
    st.session_state.page = "Wardrobe Collection"

# Page routing with imports for external pages
if st.session_state.page == "Home":
    import home
    importlib.reload(home)  # Reload the module to refresh content
elif st.session_state.page == "Colour Analysis":
    import colouranalysis
    importlib.reload(colouranalysis)  # Reload the module to refresh content
elif st.session_state.page == "Wardrobe Collection":
    import wardrobe
    importlib.reload(wardrobe)  # Reload the module to refresh content
