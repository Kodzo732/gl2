from flask import Flask, request, jsonify
from gl_api_requester import GLAPIRequester

app = Flask(__name__)
req = GLAPIRequester()

@app.route("/alliance")
def alliance():
    name = request.args.get("name")
    if not name:
        return jsonify({"error": "Missing alliance name"}), 400

    try:
        alliance = req.get_alliance(name=name)
        members = alliance.get("members", [])
        return jsonify({"members": [{"name": m.get("name")} for m in members]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
