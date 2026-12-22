
import os
import tempfile
from dotenv import load_dotenv
from inference_sdk import InferenceHTTPClient, InferenceConfiguration

load_dotenv()

API_KEY = os.getenv("ROBOFLOW_API_KEY")
WORKFLOW_ID = os.getenv("ROBOFLOW_WORKFLOW_ID")



def predict_disease(image):

    if not API_KEY:
        raise ValueError("Roboflow API key is missing.")

    if not WORKFLOW_ID:
        raise ValueError("Roboflow workflow ID is missing.")

    client = InferenceHTTPClient(
        api_url="https://serverless.roboflow.com",
        api_key=API_KEY
    ).configure(
        InferenceConfiguration(api_key_transport="header")
    )

    temp_path = None

    try:
        # Create a temporary image file
        with tempfile.NamedTemporaryFile(
            suffix=".jpg",
            delete=False
        ) as temp_file:
            temp_path = temp_file.name

        # Save the image after closing the temporary file
        image.save(temp_path, format="JPEG")

        # Run Roboflow workflow
        result = client.run_workflow(
            workspace_name="kaanyas-workspace",
            workflow_id=WORKFLOW_ID,
            images={
                "image": temp_path
            },
            use_cache=True
        )

        return result

    finally:
        # Delete temporary image after prediction
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
