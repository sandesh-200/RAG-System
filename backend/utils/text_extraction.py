import pdfplumber

def extract_text_from_pdf(file_path:str) -> str:
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_text_txt_md(file_path:str)->str:
    with open(file_path,"r",encoding="utf-8",errors="ignore") as f:
        return f.read()