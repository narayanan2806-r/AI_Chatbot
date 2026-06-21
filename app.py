from flask import Flask, request, jsonify
from backend.chatbot.engine import chat


app = Flask(__name__)


# ----------------------------
# Home test
# ----------------------------

@app.route("/")
def home():

    return "AI Chatbot is running"



# ----------------------------
# Single question API
# ----------------------------

@app.route("/chat", methods=["POST"])
def chatbot():

    try:

        data = request.get_json()

        user_question = data.get("message")


        if not user_question:

            return jsonify({
                "error": "No question provided"
            }), 400



        answer = chat(
            user_question
        )


        return jsonify({

            "question": user_question,

            "answer": answer

        })


    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500





# ----------------------------
# Multiple question testing API
# ----------------------------

@app.route("/batch_chat", methods=["POST"])
def batch_chat():

    try:

        data = request.get_json()

        questions = data.get("questions")


        if not questions:

            return jsonify({

                "error": "No questions provided"

            }), 400



        results = []


        for question in questions:


            answer = chat(
                question
            )


            results.append({

                "question": question,

                "answer": answer

            })



        return jsonify(results)



    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500





# ----------------------------
# Run server
# ----------------------------

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )