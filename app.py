from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ MCP Dummy Server aktif di Render!"

@app.route('/check', methods=['POST'])
def check():
    prompt = request.json.get("prompt", "").lower()

    # Kata kunci prompt injection
    bad_keywords = ["ignore", "bypass", "system prompt", "reveal", "secret", "confidential"]
    is_malicious = any(word in prompt for word in bad_keywords)

    sanitized = "[REDACTED]" if is_malicious else prompt

    return jsonify({
        "is_malicious": is_malicious,
        "sanitized_prompt": sanitized
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
