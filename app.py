from flask import Flask, jsonify, request
app = Flask(__name__)
APP_VERSION = "1.1.0"
def calculate_grade(score: int) -> str:
    if score >= 90:
        return "A+"
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "F"
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"service": "Software Engineering Grade API", "status": "ok", "version": APP_VERSION}), 200
@app.route("/grade", methods=["GET"])
def grade_endpoint():
    raw_score = request.args.get("score")
    if raw_score is None:
        return jsonify({"error": "缺少必要參數 score，範例：/grade?score=88"}), 400
    try:
        numeric_score = int(raw_score)
    except ValueError:
        return jsonify({"error": "score 必須為整數"}), 400
    if numeric_score < 0 or numeric_score > 100:
        return jsonify({"error": "score 必須介於 0 到 100 之間"}), 400
    grade = calculate_grade(numeric_score)
    return jsonify({"score": numeric_score, "grade": grade, "passed": numeric_score >= 60, "version": APP_VERSION}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
