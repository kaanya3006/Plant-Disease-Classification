# Tomato Leaf Disease Classification

A machine learning application that identifies diseases in tomato leaves using image classification. Users can upload a leaf image and get a predicted disease along with the model's confidence score.

## Project Overview

This project uses a trained **ConvNeXt-Tiny** model to classify tomato leaf images into four categories:

- Early Blight
- Healthy
- Late Blight
- Septoria

The model is trained using a dataset managed through Roboflow. A Streamlit-based frontend allows users to upload images and view predictions.

## Technologies Used

- **Python** – Main programming language
- **Streamlit** – User interface
- **Roboflow** – Dataset management, model training and inference workflow
- **ConvNeXt-Tiny** – Image classification model
- **Inference SDK** – Connecting the application to the Roboflow workflow
- **Pillow** – Image handling and processing
- **python-dotenv** – Loading environment variables

## Project Structure

```text
Plant-Disease-Classification/
│
├── app.py
├── inference.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Plant-Disease-Classification
```

### 3. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

### 4. Install the required libraries

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory and add your Roboflow credentials:

```env
ROBOFLOW_API_KEY=your_api_key
ROBOFLOW_WORKSPACE=your_workspace_name
ROBOFLOW_WORKFLOW_ID=your_workflow_id
```

Replace the placeholder values with your own credentials.

**Note:** Never upload your `.env` file or share your private API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. The user uploads a tomato leaf image.
2. The image is processed by the application.
3. The image is sent to the deployed Roboflow inference workflow.
4. The trained model predicts the most likely class.
5. The application displays the predicted disease and confidence score.

## Model Evaluation

The model was evaluated using a separate test dataset.

| Metric | Score |
|---|---:|
| Accuracy | 95.83% |
| Precision | 98.2% |
| Recall | 95.7% |
| F1-Score | 96.9% |

*Note: Accuracy is calculated from the test confusion matrix. The other metrics are reported by Roboflow.*

## Project Links

- **Roboflow Project:** [Add your Roboflow project link]
- **GitHub Repository:** [Add your GitHub repository link]

## Limitations

- The application is designed specifically for the four tomato leaf categories included in the project.
- Prediction results depend on image quality and the training dataset.
- Near-duplicate images across different dataset splits may affect the reliability of evaluation results.

## Future Improvements

- Expand the dataset to include more tomato diseases.
- Improve classification performance using additional training data.
- Explore deployment options for easier access to the application.

## Live Demo

Try the application here:

[Tomato Leaf Disease Classification – Live App](https://plant-disease-classification-ckv4rtbmdsdlqvlye3usma.streamlit.app/)