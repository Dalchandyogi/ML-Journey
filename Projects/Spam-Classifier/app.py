from pathlib import Path
import pickle
import streamlit as st

from src.text_preprocessing import transform_text

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"


@st.cache_resource
def load_artifacts():
    with open(MODEL_DIR / "vectorizer.pkl", "rb") as vec_file:
        vectorizer = pickle.load(vec_file)

    with open(MODEL_DIR / "model.pkl", "rb") as model_file:
        model = pickle.load(model_file)

    return vectorizer, model


def clear_prediction():
    st.session_state.prediction = None


st.title("Spam Classifier")

vectorizer, model = load_artifacts()

if "prediction" not in st.session_state:
    st.session_state.prediction = None

message = st.text_area(
    "Enter a message to classify :",
    height=150,
    key="message_input",
    on_change=clear_prediction,
)

if st.button("Predict"):
    if not message.strip():
        st.session_state.prediction = None
        st.warning("Please enter a message first.")
    else:
        # 1. Preprocess text
        processed_text = transform_text(message)

        # 2. Vectorize text
        vector_input = vectorizer.transform([processed_text])

        # 3. Predict class
        st.session_state.prediction = int(model.predict(vector_input)[0])

if st.session_state.prediction == 1:
    st.error("**Spam**")
elif st.session_state.prediction == 0:
    st.success("**Not Spam (Ham)**")