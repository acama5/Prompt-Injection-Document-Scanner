from reportlab.pdfgen import canvas

# create a new PDF file
pdf = canvas.Canvas("testDocument.pdf")

# add a title
pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(100, 750, "Intro into Prompt Injection")

# content of the file
pdf.setFont("Helvetica", 12)
pdf.drawString(100, 700, "This is a file that explains Prompt Injection.")
pdf.drawString(100, 680, "Prompt injection is a type of attack against AI systems.")
pdf.drawString(100, 660, "Attackers may hide malicious instructions in documents, so be careful and stay safe.")

# save the file
pdf.save()

print("Test PDF created successfully!")
