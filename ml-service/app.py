# app.py
from flask import Flask, request, jsonify
from nlp_processor import summarize_response, extract_themes, detect_sentiment
from anomaly_detector import is_anomalous

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data received"}), 400

        responses = data.get('responses', [])
        if not responses:
            return jsonify({"error": "No responses provided"}), 400

        results = []
        for resp in responses:
            # Extract answers and metadata
            answers = resp.get('answers', {})
            if not answers:
                continue

            # Convert all answer values to strings
            full_text = " ".join(str(val) for val in answers.values())

            # Optional fields
            student_id = resp.get("student_id", "unknown")
            name = resp.get("name", "Anonymous")
            department = resp.get("department", "N/A")
            year = resp.get("year", "N/A")

            # NLP Processing
            summary = summarize_response(full_text)
            themes = extract_themes(full_text)
            sentiment = detect_sentiment(full_text)

            # Anomaly Detection
            is_anom, score = is_anomalous(resp)

            # Build result
            results.append({
                "student_id": student_id,
                "name": name,
                "department": department,
                "year": year,
                "summary": summary,
                "themes": themes,
                "sentiment": sentiment,
                "anomaly_score": round(score, 2),
                "is_anomalous": bool(is_anom)
            })

            # Log for debugging
            print(f"📊 Analyzed: {name} | Anomalous: {is_anom} | Score: {score}")

        return jsonify({"results": results})

    except Exception as e:
        print(f"❌ Error in /analyze: {str(e)}")
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@app.route('/')
def home():
    return jsonify({
        "status": "ML Microservice Running",
        "endpoints": {
            "POST /analyze": "Analyze survey responses (NLP + Anomaly Detection)"
        }
    })


if __name__ == '__main__':
    print("🚀 Starting ML Microservice...")
    print("💡 Send POST /analyze with JSON containing 'responses' array")
    app.run(host='0.0.0.0', port=5000, debug=True)