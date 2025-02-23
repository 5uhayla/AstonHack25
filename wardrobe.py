import streamlit as st
import os
import json
from PIL import Image

# Set up directories
WARDROBE_DIR = "wardrobe"
WARDROBE_JSON = os.path.join(WARDROBE_DIR, "wardrobe.json")

os.makedirs(WARDROBE_DIR, exist_ok=True)

# Load wardrobe data (ensuring persistence)
if "wardrobe_data" not in st.session_state:
    if os.path.exists(WARDROBE_JSON):
        with open(WARDROBE_JSON, "r") as file:
            st.session_state.wardrobe_data = json.load(file)
    else:
        st.session_state.wardrobe_data = {"Top": [], "Bottom": [], "Shoes": []}

# Initialize separate indices for each category
if "indices" not in st.session_state:
    st.session_state.indices = {"Top": 0, "Bottom": 0, "Shoes": 0}

st.title("My Wardrobe")

# Upload clothing items
st.subheader("Upload Clothing Items")
category = st.selectbox("Select clothing category", ["Top", "Bottom", "Shoes"])
uploaded_file = st.file_uploader("Upload an item of clothing", type=["jpg", "png"])

if uploaded_file and category:
    img_path = os.path.join(WARDROBE_DIR, uploaded_file.name)

    # Save file
    with open(img_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Add to wardrobe (prevent duplicates)
    if img_path not in st.session_state.wardrobe_data[category]:
        st.session_state.wardrobe_data[category].append(img_path)

        # Save updated JSON file
        with open(WARDROBE_JSON, "w") as file:
            json.dump(st.session_state.wardrobe_data, file)

        st.success(f"{uploaded_file.name} added to {category}")


# Define callback functions for scrolling
def prev_item(category):
    """Move to the previous item if possible"""
    if st.session_state.indices[category] > 0:
        st.session_state.indices[category] -= 1

def next_item(category):
    """Move to the next item if possible"""
    if st.session_state.indices[category] < len(st.session_state.wardrobe_data[category]) - 1:
        st.session_state.indices[category] += 1


st.subheader("Outfit Carousel")

# Display wardrobe with separate scrolls per category
for category in ["Top", "Bottom", "Shoes"]:
    items = st.session_state.wardrobe_data[category]

    if items:
        index = st.session_state.indices[category]

        # Ensure the index is within bounds
        if index >= len(items):
            st.session_state.indices[category] = max(0, len(items) - 1)
            index = st.session_state.indices[category]

        img = Image.open(items[index])
        width, height = img.size

        # Adjust image sizes while maintaining aspect ratio
        #new_width = int(width * 0.5)  # Reduce width for all images
        #new_height = int(height * 0.4)

        if category == "Bottom":
            new_height = int(height * 2)  # Reduce height more for bottoms
        if category == "Shoes":
            new_width = int(width * 0.5)
        img = img.resize((200, 300))

        # Layout: Left Button | Image | Right Button
        col1, col2, col3 = st.columns([1, 3, 1])

        with col1:
            st.button("⬅️", key=f"prev_{category}", on_click=prev_item, args=(category,))

        with col2:
            st.image(img, use_container_width=False)  # Prevent stretching

        with col3:
            st.button("➡️", key=f"next_{category}", on_click=next_item, args=(category,))
    else:
        st.write("No items uploaded yet.")
