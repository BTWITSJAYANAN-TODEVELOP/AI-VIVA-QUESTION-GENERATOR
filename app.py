from flask import Flask, render_template, request, send_file
import os

from modules.pdf_extractor import extract_text_from_pdf
from modules.preprocess import preprocess_text
from modules.keyword_extractor import extract_keywords
from modules.question_generator import generate_viva_questions
from modules.checklist_generator import generate_checklist
from modules.marks_allocator import allocate_marks
from modules.pdf_generator import generate_pdf

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["OUTPUT_FOLDER"] = "outputs"

# Ensure folders exist
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["OUTPUT_FOLDER"], exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get uploaded PDF
        pdf = request.files["pdf"]
        pdf_path = os.path.join(app.config["UPLOAD_FOLDER"], pdf.filename)
        pdf.save(pdf_path)

        # NLP Pipeline
        raw_text = extract_text_from_pdf(pdf_path)
        tokens = preprocess_text(raw_text)
        keywords = extract_keywords(tokens)

        # Question Generation
        questions = generate_viva_questions(keywords)

        # Checklist Generation
        checklist = generate_checklist(keywords)

        # Marks Allocation
        total_marks = allocate_marks(questions)

        # Generate PDF
        output_pdf_path = os.path.join(
            app.config["OUTPUT_FOLDER"], "Viva_Questions.pdf"
        )
        generate_pdf(questions, checklist, total_marks, output_pdf_path)

        return render_template(
            "result.html",
            questions=questions,
            checklist=checklist,
            total_marks=total_marks
        )

    return render_template("index.html")


@app.route("/download")
def download_pdf():
    return send_file(
        os.path.join(app.config["OUTPUT_FOLDER"], "Viva_Questions.pdf"),
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)
