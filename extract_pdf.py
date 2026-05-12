import PyPDF2
import sys

def extract_text(pdf_path, output_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page_num in range(len(reader.pages)):
                text += f"--- Page {page_num + 1} ---\n"
                text += reader.pages[page_num].extract_text() + "\n\n"
            
            with open(output_path, 'w', encoding='utf-8') as out_file:
                out_file.write(text)
            print(f"Successfully extracted text to {output_path}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf.py <input_pdf> <output_txt>")
    else:
        extract_text(sys.argv[1], sys.argv[2])
