from flask import Flask, jsonify, request
from flask_cors import CORS
from analyzer import analyse_project

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to BriefReady!",
        "status": "Backend is running successfully"
    })


@app.route("/analyse", methods=["POST"])
def analyse():

    data = request.get_json()

    if not data or not data.get("project_text", "").strip():
        return jsonify({
            "error": "Please enter a project description."
        }), 400

    project_text = data["project_text"]

    result = analyse_project(project_text)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)