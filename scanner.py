import pymupdf

def readPDF(filename):
    with pymupdf.open(filename) as document:
        documentText = ""
        for page in document:
            documentText += page.get_text()
    return documentText
