from flask import Flask, render_template, request
import whisper
import tempfile
from textblob import TextBlob

app = Flask(__name__)

model = whisper.load_model("small")

@app.route("/", methods=["GET","POST"])
def index():

    text = ""
    sentiment = ""

    if request.method == "POST":

        file = request.files.get("audio")

        if file and file.filename != "":

            # temporary file create
            with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp:
                file.save(temp.name)

                # speech to text
                result = model.transcribe(temp.name)

                text = result["text"]

                # sentiment analysis
                analysis = TextBlob(text)

                if analysis.sentiment.polarity > 0:
                    sentiment = "Positive 😊"

                elif analysis.sentiment.polarity < 0:
                    sentiment = "Negative 😠"

                else:
                    sentiment = "Neutral 😐"

    return render_template("index.html", text=text, sentiment=sentiment)


if __name__ == "__main__":
    app.run(debug=True)