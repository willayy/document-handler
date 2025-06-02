import os
from prompt_toolkit import prompt
from openai_analyzer import OpenAiAnalyzer
from tesseract_ocr import TesseractOCR


def main():
    print("Welcome to the PDF Analyzer!")

    pdf_directory = None
    while True:
        pdf_directory = prompt("Enter the path to the PDF directory: ")
        if os.path.isdir(pdf_directory):
            print(f"Using PDF directory: {pdf_directory}")
            break
        print("Invalid directory. Please try again.")

    pdf_list = []
    for filename in os.listdir(pdf_directory):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pdf_directory, filename)
            pdf_list.append(pdf_path)
            print(f"Found PDF: {filename}")

    ocr = TesseractOCR()
    analyzer = OpenAiAnalyzer()
    dynamic_system_prompt = (
        lambda text: f"You are an helpful expert text analyzer. Use the following text to answer all future questions: {text}"
    )
    find_value_dynamic_prompt = (
        lambda category: f"Find the value of {category} in the text."
    )
    find_source_dynamic_prompt = (
        lambda category, value: f"Find and cite the part of the text that says the value of {category} is {value}."
    )
    categories = ["total_amount", "due_date", "invoice_number"]
    while len(pdf_list) > 0:
        pdf = pdf_list.pop(0)
        transcription = ocr.transcribe(pdf)
        analysis_result = analyzer.analyze(
            transcription,
            dynamic_system_prompt,
            find_value_dynamic_prompt,
            find_source_dynamic_prompt,
            categories,
        )
        print(f"Analysis for {pdf}: {analysis_result}")


if __name__ == "__main__":
    main()
