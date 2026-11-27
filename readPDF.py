import pymupdf

# open the PDF document
document = pymupdf.open("testDocument.pdf")

# read the text for all of the pages
for page in document:
    text = page.get_text()
    print(text)

# safely close the PDF
document.close()
