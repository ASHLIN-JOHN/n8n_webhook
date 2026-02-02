from flask import Flask, request, jsonify, send_file
import requests

app = Flask(__name__)

# ⚠️ IMPORTANT: Replace this with your actual n8n webhook URL
# Example: "https://your-n8n-instance.com/webhook/username-form"
N8N_WEBHOOK_URL = "https://ashlin192.app.n8n.cloud/webhook-test/4f37e4cd-8ffa-4cfb-937a-0450de9a4643"


@app.route("/")
def index():
    """Serve the HTML form"""
    return send_file("main.html")


@app.route("/submit", methods=["POST"])
def submit():
    """Handle form submission and forward to n8n"""
    try:
        data = request.get_json()
        username = data.get("username")

        if not username:
            return jsonify({"error": "Username is required"}), 400

        print(f"📨 Received username: {username}")

        # Forward to n8n webhook
        if N8N_WEBHOOK_URL != "YOUR_N8N_WEBHOOK_URL_HERE":
            n8n_response = requests.post(
                N8N_WEBHOOK_URL,
                json={"username": username},
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            print(f"📡 n8n response: {n8n_response.status_code}")
            
            if n8n_response.ok:
                return jsonify({
                    "message": f"Username '{username}' sent to n8n successfully!",
                    "n8n_status": n8n_response.status_code
                })
            else:
                return jsonify({
                    "error": f"n8n returned error: {n8n_response.status_code}"
                }), 500
        else:
            # For testing without n8n configured
            print("⚠️ n8n webhook URL not configured - data received but not forwarded")
            return jsonify({
                "message": f"Username '{username}' received! (n8n not configured yet)",
                "username": username
            })

    except requests.exceptions.RequestException as e:
        print(f"❌ Error connecting to n8n: {e}")
        return jsonify({"error": f"Failed to connect to n8n: {str(e)}"}), 500
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🚀 Starting server at http://localhost:5000")
    print("📝 Open http://localhost:5000 in your browser")
    print("⚠️ Don't forget to set your n8n webhook URL in the code!")
    app.run(debug=True, host="0.0.0.0", port=5000)
