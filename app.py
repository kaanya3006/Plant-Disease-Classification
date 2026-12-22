from inference import predict_disease
import streamlit as st
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Tomato Leaf Disease Classification",
    page_icon="🍃",
    layout="wide"
)

# Sidebar
st.sidebar.title("🍃 About the Project")
st.sidebar.write(
    "This application uses machine learning to identify "
    "diseases in tomato leaves."
)

st.sidebar.divider()

st.sidebar.subheader("How to Use")
st.sidebar.write("1. Upload a tomato leaf image.")
st.sidebar.write("2. Preview the uploaded image.")
st.sidebar.write("3. Click the Predict Disease button.")
st.sidebar.write("4. View the prediction and confidence score.")

st.sidebar.divider()
st.sidebar.caption("Tomato Leaf Disease Classification")

# Main heading
st.title("🍃 Tomato Leaf Disease Classification")

st.write(
    "An image-based classification system that helps identify "
    "common tomato leaf diseases."
)

st.info(
    "Upload a clear image of a tomato leaf to get started."
)

st.divider()

# Disease categories
st.subheader("Disease Categories")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("🌿 **Healthy**")

with col2:
    st.markdown("🍂 **Early Blight**")

with col3:
    st.markdown("🍁 **Late Blight**")

with col4:
    st.markdown("🌱 **Septoria**")

st.divider()

# Image upload and preview
left_col, right_col = st.columns(2, gap="large")

with left_col:
    st.subheader("Upload Image")

    uploaded_file = st.file_uploader(
        "Choose a tomato leaf image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        st.success("Image uploaded successfully!")

with right_col:
    st.subheader("Image Preview")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file).convert("RGB")
            st.image(
                image,
                caption="Uploaded Tomato Leaf",
                use_container_width=True
            )
        except Exception:
            st.error("Unable to read the uploaded image.")

    else:
        st.info("Your uploaded image will appear here.")



# Prediction section
st.divider()
st.subheader("Disease Prediction")

if uploaded_file is not None:

    if st.button("🔍 Predict Disease", use_container_width=True):

        try:
            with st.spinner("Analysing your tomato leaf image..."):

                image = Image.open(uploaded_file).convert("RGB")
                result = predict_disease(image)

           
            # Extract prediction from Roboflow response
            prediction_data = result[0]["predictions"]

            predicted_class = prediction_data["top"]
            confidence = prediction_data["confidence"]

            # Convert confidence to percentage
            confidence_percentage = confidence * 100

            # Display prediction result
            st.success("Prediction completed successfully!")

            st.divider()

            st.subheader("Disease Prediction Result")

            st.markdown(f"### {predicted_class.title()}")

            st.metric(
                    label="Confidence Score",
                    value=f"{confidence_percentage:.2f}%"
                )

            st.progress(confidence)

            # Display a short description
            st.info(
                f"The model predicts that the uploaded tomato leaf "
                f"shows signs of {predicted_class.title()}."
            )


        except Exception as e:
            st.error(f"Prediction failed: {e}")

        else:
            st.caption("Upload an image first to enable prediction.")
