from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Asia War Video Server"

@app.route("/war")
def war():
    a = request.args.get("country1", "")
    b = request.args.get("country2", "")

    if not a or not b or a == b:
        return jsonify({"error": "국가를 확인해줘"}), 400

    return jsonify({
        "status": "accepted",
        "country1": a,
        "country2": b,
        "message": "영상 생성 기능은 아직 연결 전입니다."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
