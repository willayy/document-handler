import subprocess
import pytest

@pytest.fixture()
def test_tesseract_ocr_and_openai_analyzer():
    """
    Fixture to test the integration of Tesseract OCR and OpenAI Analyzer.
    This fixture runs the main script with specified arguments and checks if it executes successfully.
    """
    # run the main script with arguments
    result = subprocess.run(
        [
            "python3",
            "src/main.py",
            "--pdf_directory",
            "tests/data",
            "--categories",
            "Issuing bank",
            "Benificiary",
            "LC number",
            "Amount",
            "Date of issue",
            "Date of expiry",
            "--system_prompt",
        ],
        capture_output=True,
        text=True,
        check=True
    )
    # Check if the script ran successfully
    print(result.stdout)
    assert result.returncode == 0, f"Script failed with error: {result.stderr}"
