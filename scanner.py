import pymupdf
import re
import unicodedata
import base64

def readPDF(filename):
    with pymupdf.open(filename) as document:
        documentText = ""
        for page in document:
            documentText += page.get_text()
    return documentText

def normalizeText(text):
    # Unicode characters
    text = unicodedata.normalize("NFKC", text)
    invisibleCharacters = [
        "\u200b",
        "\u200c",
        "\u200d",
        "\ufeff"
    ]

    for character in invisibleCharacters:
        text = text.replace(character, "")

    # lowercase
    text = text.lower()
    # repeated whitespace becomes single space
    text = re.sub(r"\s+", " ", text)
    return text.strip()

# decoding for Base64 content
def decodeContent(text):
    words = text.split()
    # decoded content will be stored here 
    decodedText = ""

    # examine each word which will decode the word if possible, if not it continues 
    for word in words:
        try:
            # decode the Base64 content
            decodedBytes = base64.b64decode(word, validate=True)
            # convert decoded bytes into readable text
            decodedWord = decodedBytes.decode("utf-8")
            # add decoded content
            decodedText += decodedWord + " "
        except (ValueError, UnicodeDecodeError):
            # keep ordinary text unchanged
            decodedText += word + " "

    return text + " " + decodedText
