from flask import Flask, request, render_template, jsonify
from chatbot_logic import process_input

app = Flask(__name__)

@app.route("/")
def home():
    print("Homepage loaded")  # Add this line
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_response():
    try:
        data = request.get_json(force=True)
        print("✅ Data received:", data)

        user_input = data.get("message", "")
        print("📥 User input:", user_input)

        from chatbot_logic import process_input
        response = process_input(user_input)
        print("💬 Chatbot response:", response)

        return jsonify({"response": response})
    except Exception as e:
        print("❌ ERROR in /get route:", e)
        return jsonify({"response": "An error occurred."})



if __name__ == "__main__":
    app.run(debug=True)
