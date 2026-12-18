"""GeneAI Flask Backend — Educational & Research DNA Sequence Analysis."""

from __future__ import annotations

from flask import Flask, jsonify, render_template, request

from bioinformatics.ai_insights import generate_demo_ai_insights
from bioinformatics.dna_analyzer import (
    BIOPYTHON_AVAILABLE,
    BIOPYTHON_VERSION,
    SequenceValidationError,
    analyze_dna_sequence,
)
from bioinformatics.sample_sequences import SAMPLE_SEQUENCES

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB max upload for text/FASTA

ALLOWED_EXTENSIONS = {"txt", "fasta", "fa", "fna", "seq"}


def _is_allowed_file(filename: str) -> bool:
    if "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    return ext in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    """Serve the main GeneAI web application."""
    return render_template("index.html")


@app.route("/api/health", methods=["GET"])
def health_check():
    """Report server and Biopython engine status."""
    return jsonify(
        {
            "status": "ok",
            "biopython_available": BIOPYTHON_AVAILABLE,
            "biopython_version": BIOPYTHON_VERSION,
        }
    )


@app.route("/api/samples", methods=["GET"])
def get_samples():
    """Return synthetic and public research sample DNA sequences."""
    return jsonify({"samples": SAMPLE_SEQUENCES})


@app.route("/api/analyze", methods=["POST"])
def analyze_sequence_endpoint():
    """Validate and analyze a pasted DNA or FASTA sequence."""
    payload = request.get_json(silent=True) or {}
    raw_sequence = payload.get("sequence", "")

    try:
        analysis = analyze_dna_sequence(raw_sequence)
        ai_insights = generate_demo_ai_insights(analysis)
        return jsonify({"analysis": analysis, "ai_insights": ai_insights})
    except SequenceValidationError as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/upload", methods=["POST"])
def upload_sequence_file():
    """Accept a .txt or .fasta/.fa file upload and analyze its DNA sequence."""
    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return jsonify({"error": "Please choose a .txt or .fasta file to upload."}), 400

    if not _is_allowed_file(uploaded.filename):
        return (
            jsonify(
                {
                    "error": (
                        "Unsupported file type. Please upload a plain text (.txt) or "
                        "FASTA (.fasta, .fa, .fna) file containing synthetic or public research DNA."
                    )
                }
            ),
            400,
        )

    try:
        raw_text = uploaded.read().decode("utf-8")
    except UnicodeDecodeError:
        return (
            jsonify(
                {
                    "error": "Could not read file as UTF-8 text. Please ensure the file is plain text or FASTA."
                }
            ),
            400,
        )

    try:
        analysis = analyze_dna_sequence(raw_text)
        ai_insights = generate_demo_ai_insights(analysis)
        return jsonify(
            {
                "filename": uploaded.filename,
                "raw_text": raw_text,
                "analysis": analysis,
                "ai_insights": ai_insights,
            }
        )
    except SequenceValidationError as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
