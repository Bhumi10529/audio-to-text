from flask import Flask, render_template, request
import whisper
import tempfile

app = Flask(__name__)

model = whisper.load_model("small")

@app.route("/", methods=["GET","POST"])
def index():

    text = ""

    if request.method == "POST":

        file = request.files["audio"]

        if file:

            # create temporary file
            with tempfile.NamedTemporaryFile(delete=False) as temp:

                file.save(temp.name)

                result = model.transcribe(temp.name)

                text = result["text"]

    return render_template("index.html", text=text)


if __name__ == "__main__":
    app.run(debug=True)