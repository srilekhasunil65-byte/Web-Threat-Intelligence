from flask import Flask, render_template, request
from database import initialize_database, save_threat, get_all_threats
from threat_analyzer import analyze_indicator
from virustotal import check_indicator

app = Flask(__name__)

initialize_database()


@app.route("/", methods=["GET", "POST"])
def dashboard():

    result = None
    vt_result = None

    if request.method == "POST":

        indicator = request.form.get("indicator", "").strip()

        if indicator:

            result = analyze_indicator(indicator)

            if result["type"] in ["IP Address", "Domain", "URL"]:

                vt_result = check_indicator(
                    indicator,
                    result["type"]
                )

            else:
                vt_result = {
                    "status": "VirusTotal supports IP, Domain and URL checks here."
                }

            save_threat(
                indicator,
                result["type"],
                result["severity"],
                result["description"]
            )

    threats = get_all_threats()

    return render_template(
        "index.html",
        result=result,
        vt_result=vt_result,
        threats=threats
    )


if __name__ == "__main__":
    app.run(debug=True)