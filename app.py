import streamlit as st

from src.pipeline import Pipeline


@st.cache_resource(show_spinner=False)
def load_pipeline() -> Pipeline:
    """Load the spam detection pipeline once per session."""
    return Pipeline()


def main() -> None:
    st.set_page_config(page_title="Spam Email Detector", page_icon="📧")
    st.title("Spam Email Detector")
    st.caption("Paste an email body and classify it as Spam or Not Spam.")

    try:
        pipeline = load_pipeline()
    except Exception as exc:  # noqa: BLE001 - surface full message to user
        st.error(
            "Failed to load the model artifacts. "
            "Ensure files exist at the configured paths."
        )
        st.exception(exc)
        return

    with st.form("prediction-form"):
        email_text = st.text_area(
            "Email text",
            placeholder="Dear user, you have won $1,000,000! Click here...",
            height=240,
        )
        submitted = st.form_submit_button("Classify")

    if submitted:
        if not email_text.strip():
            st.warning("Please enter some email text to classify.")
            return

        with st.spinner("Running model..."):
            prediction = pipeline.predict(email_text)

        st.success(f"Prediction: {prediction}")

    st.divider()
    st.write(
        "Model and vectorizer paths are configured in `config/config.py`. "
        "Update those if you move the artifacts."
    )


if __name__ == "__main__":
    main()
