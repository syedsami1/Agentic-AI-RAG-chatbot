import requests
from pathlib import Path

PDF_URL = "https://konverge.ai/pdf/Ebook-Agentic-AI.pdf"
OUTPUT_PATH = Path("data/raw/agentic_ai.pdf")

def download_pdf():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    if OUTPUT_PATH.exists():
        print("PDF already exists. Skipping download.")
        return

    response = requests.get(PDF_URL, timeout=60)
    response.raise_for_status()

    with open(OUTPUT_PATH, "wb") as f:
        f.write(response.content)

    print("PDF downloaded successfully.")

if __name__ == "__main__":
    download_pdf()
