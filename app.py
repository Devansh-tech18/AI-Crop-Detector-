import streamlit as st
from PIL import Image
from io import BytesIO

# --- Configuration & Styling ---
st.set_page_config(
    page_title="AgriVision: Crop Detector Prototype",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- Title and Description ---
st.title("🌱 AgriVision: AI Crop Health Detector")
st.markdown("---")
st.subheader("Upload a Leaf Photo for Instant Diagnosis")

# --- 1. File Uploader Component ---
uploaded_file = st.file_uploader(
    "Choose a JPG or PNG image of a plant leaf...",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Read the image file
    image = Image.open(uploaded_file)
    
    # Display the uploaded image
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.markdown("---")
    
    # --- 2. The Diagnosis Button ---
    # This button simulates the model inference process
    if st.button('🔬 **Run Diagnosis**'):
        # --- 3. The Result Simulation (Hardcoded 30% Progress) ---
        
        # In a real app, you would pass 'image' to your ML model here.
        # prediction = your_model.predict(image) 
        
        # Hardcoded results for the 30% prototype:
        disease_name = "Potato Late Blight"
        confidence_score = 0.94
        treatment_plan = "Immediate Action: Apply copper-based fungicide and remove affected leaves to prevent spread."
        
        # Display the results in a structured format
        st.success("✅ **DIAGNOSIS COMPLETE**")
        st.markdown(f"## **Result: {disease_name}**")
        st.info(f"**Confidence:** {confidence_score*100:.1f}%")

        # --- Recommendation Section ---
        st.markdown("### 🧑‍🌾 Actionable Recommendation")
        st.warning(treatment_plan) 
        st.markdown("---")
        
else:
    st.info("Awaiting image upload...")