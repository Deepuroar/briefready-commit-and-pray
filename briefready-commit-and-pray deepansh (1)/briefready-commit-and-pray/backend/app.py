import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from flask import Flask, jsonify, request
from flask_cors import CORS
from ai_service import analyze_with_ai
from io import BytesIO
from docx import Document
from flask import send_file
app = Flask(__name__)

CORS(
    app,
    resources={r"/api/*": {"origins": "*"}},
    methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"]
)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "BriefReady Flask backend is running!"
    })

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    description = data.get("projectDescription", "").strip()

    if not description:
        return jsonify({
            "status": "error",
            "message": "Project description is required"
        }), 400

    try:
        result = analyze_with_ai(description)

        return jsonify({
            "status": "success",
            "originalRequest": description,
            "analysis": result
        })

    except Exception as error:
        print("AI analysis error:", error)
        return jsonify({
            "status": "error",
            "message": "AI analysis failed. Check the Flask terminal."
        }), 500
@app.route("/api/export-docx", methods=["POST"])
def export_docx():
    data = request.get_json(silent=True) or {}
    brief_text = data.get("brief", "")

    if not brief_text.strip():
        return jsonify({
            "status": "error",
            "message": "Project brief is empty"
        }), 400

    document = Document()
    document.add_heading("BriefReady - Project Brief", 0)

    for line in brief_text.splitlines():
        document.add_paragraph(line)

    file_stream = BytesIO()
    document.save(file_stream)
    file_stream.seek(0)

    return send_file(
        file_stream,
        as_attachment=True,
        download_name="BriefReady_Project_Brief.docx",
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )

@app.route("/api/export-pdf", methods=["POST"])
def export_pdf():
    data = request.get_json(silent=True) or {}
    brief_text = data.get("brief", "")
    title = data.get("title", "BriefReady Project Brief")

    if not brief_text.strip():
        return jsonify({
            "status": "error",
            "message": "Project brief is empty"
        }), 400

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y, title[:75])
    y -= 35

    pdf.setFont("Helvetica", 10)

    for line in brief_text.splitlines():
        words = line.split()
        current_line = ""

        for word in words:
            test_line = current_line + (" " if current_line else "") + word

            if pdf.stringWidth(test_line, "Helvetica", 10) > width - 100:
                if y < 50:
                    pdf.showPage()
                    pdf.setFont("Helvetica", 10)
                    y = height - 50

                pdf.drawString(50, y, current_line)
                y -= 15
                current_line = word
            else:
                current_line = test_line

        if y < 50:
            pdf.showPage()
            pdf.setFont("Helvetica", 10)
            y = height - 50

        pdf.drawString(50, y, current_line)
        y -= 15

    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="BriefReady_Project_Brief.pdf",
        mimetype="application/pdf"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5001)), debug=False)