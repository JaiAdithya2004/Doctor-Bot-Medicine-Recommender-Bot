from flask import Flask, jsonify, request, render_template
from storage import combined_query

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    prompt = data.get("prompt", "")
    
    if not prompt:
        return jsonify({"answer": "Please provide a prompt."}), 400
    
    try:
        answer = combined_query(prompt)
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"}), 500

if __name__ == "__main__":
    # For CLI usage
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        user_input = input("Input Prompt: ")
        final_output = combined_query(user_input)
        print(final_output)
    else:
        # Web interface
        app.run(debug=True)


# Structure
# {
#     promet: string;
# }

# Output
# {
#     "answer": string
# }






