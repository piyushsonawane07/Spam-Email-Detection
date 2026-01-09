import argparse
import sys

from src.pipeline import Pipeline


def classify_text(text: str, pipeline: Pipeline) -> None:
    """Run prediction and print the result."""
    prediction = pipeline.predict(text)
    print(f"Prediction: {prediction}")


def read_stdin() -> str:
    """Read multiline input from stdin until EOF."""
    print("Paste email text, then press Ctrl-D (Ctrl-Z on Windows) to submit:\n")
    try:
        content = sys.stdin.read()
    except KeyboardInterrupt:
        print("\nCancelled.")
        return ""
    return content.strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Classify an email as Spam or Not Spam."
    )
    parser.add_argument(
        "-t",
        "--text",
        help="Email text to classify. If omitted, reads from stdin.",
    )
    args = parser.parse_args()

    try:
        pipeline = Pipeline()
    except Exception as exc:  # noqa: BLE001 - keep full error for debugging
        print(
            "Failed to load model artifacts. "
            "Check paths in config/config.py and that files exist.",
            file=sys.stderr,
        )
        raise exc

    email_text = args.text.strip() if args.text else read_stdin()
    if not email_text:
        print("No email text provided.")
        return

    classify_text(email_text, pipeline)


if __name__ == "__main__":
    main()
