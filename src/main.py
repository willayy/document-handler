import os
from prompt_toolkit import prompt
from openai_analyzer import OpenAiAnalyzer
from tesseract_ocr import TesseractOCR
import argparse


def main():

    # Set up command line argument parsing
    
    parser = argparse.ArgumentParser(description="PDF Analysis Tool")

    parser.add_argument(
        "--pdf_directory",
        type=str,
        help="Path to the directory containing PDF files",
        required=True,
    )

    parser.add_argument(
        "--categories",
        type=str,
        nargs="+",
        help="List of categories to analyze in the text, e.g., total_amount due_date invoice_number",
    )

    parser.add_argument(
        "--system_prompt",
        type=str,
        default=r"You are an helpful expert text analyzer. Use the following text to answer all future questions: {text}",
        help=r"System prompt for the text analyzer, should contain {text} placeholder for the text to analyze",
    )

    parser.add_argument(
        "--find_value_prompt",
        type=str,
        default=r"Find the value of {category} in the text. Only return the value, do not include any additional text.",
        help=r"Prompt to find a value in the text, should contain {category} placeholder for the category to find",
    )

    parser.add_argument(
        "--find_source_prompt",
        type=str,
        default=r"Find and cite the part of the text that says the value of {category} is {value}. Only return cited text, do not include any additional generated text.",
        help=r"Prompt to find the source of a value in the text, should contain {category} and {value} placeholders for the category and value to find a source for",
    )

    # Parse command line arguments and validate inputs

    args = parser.parse_args()

    pdf_directory = args.pdf_directory
    if not os.path.isdir(pdf_directory):
        print(f"Error: The directory {pdf_directory} does not exist.")
        return
    if not os.access(pdf_directory, os.R_OK):
        print(f"Error: The directory {pdf_directory} is not readable.")
        return
    if not os.listdir(pdf_directory):
        print(f"Error: The directory {pdf_directory} is empty.")
        return

    categories = args.categories
    if not categories:
        print("Error: No categories provided for analysis.")
        return

    system_prompt_string = args.system_prompt
    if "{text}" not in system_prompt_string:
        print("Error: System prompt must contain the {text} placeholder.")
        return

    find_value_prompt_string = args.find_value_prompt
    if "{category}" not in find_value_prompt_string:
        print("Error: Find value prompt must contain the {category} placeholder.")
        return

    find_source_prompt_string = args.find_source_prompt
    if "{category}" not in find_source_prompt_string or "{value}" not in find_source_prompt_string:
        print("Error: Find source prompt must contain the {category} and {value} placeholders.")
        return

    # Collect PDF files from the specified directory and create the dynamic prompt lambdas

    pdf_list = []
    for filename in os.listdir(pdf_directory):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pdf_directory, filename)
            pdf_list.append(pdf_path)
            print(f"Found PDF: {filename}")

    dynamic_system_prompt = lambda text: system_prompt_string.replace(r"{text}", text)

    find_value_dynamic_prompt = lambda category: find_value_prompt_string.replace(
        r"{category}", category
    )

    find_source_dynamic_prompt = (
        lambda category, value: find_source_prompt_string.replace(
            r"{category}", category
        ).replace(r"{value}", value)
    )

    ocr = TesseractOCR()
    analyzer = OpenAiAnalyzer()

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
