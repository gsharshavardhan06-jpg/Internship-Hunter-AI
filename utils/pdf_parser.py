import pymupdf


def extract_pdf_text(pdf_file):

    text = ""

    with pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    ) as document:

        for page in document:

            text += page.get_text() + "\n"

    return text.strip()