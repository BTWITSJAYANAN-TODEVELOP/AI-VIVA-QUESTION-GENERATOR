from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf(questions, checklist, marks, filename):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "AI-Based Viva Question Generator")
    y -= 30

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Easy Questions (2 Marks Each)")
    y -= 20
    c.setFont("Helvetica", 11)
    for q in questions["easy"]:
        c.drawString(60, y, "- " + q)
        y -= 15

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Medium Questions (5 Marks Each)")
    y -= 20
    c.setFont("Helvetica", 11)
    for q in questions["medium"]:
        c.drawString(60, y, "- " + q)
        y -= 15

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Hard Questions (10 Marks Each)")
    y -= 20
    c.setFont("Helvetica", 11)
    for q in questions["hard"]:
        c.drawString(60, y, "- " + q)
        y -= 15

    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Evaluation Checklist")
    y -= 20
    c.setFont("Helvetica", 11)
    for item in checklist:
        c.drawString(60, y, "- " + item)
        y -= 15

    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, f"Total Marks: {marks} / 20")

    c.save()
