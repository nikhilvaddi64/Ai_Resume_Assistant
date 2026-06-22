# Extract text from PDF
# Extract text from DOCX
# Extract text from TXT


from io import BytesIO
from docx import Document
from pypdf import PdfReader

def extract_text(file):

    filename = file.filename.lower()

    content = file.file.read()

    # TXT FILE
    if filename.endswith(".txt"):
        return content.decode("utf-8")

    # DOCX FILE
    elif filename.endswith(".docx"):

        doc = Document(BytesIO(content))

        return "\n".join(
            para.text
            for para in doc.paragraphs
        )

    # PDF FILE
    elif filename.endswith(".pdf"):

        reader = PdfReader(
            BytesIO(content)
        )

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    raise Exception(
        "Unsupported file type"
    )