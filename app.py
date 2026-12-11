from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():

    rivers = [
        {"name": "River A", "level": 25},
        {"name": "River B", "level": 55},
        {"name": "River C", "level": 85}
    ]

    html = "<h1>Flood Early Warning System</h1><hr>"

    for river in rivers:

        if river["level"] < 30:
            status = "Normal"
            color = "green"

        elif river["level"] < 60:
            status = "Watch"
            color = "orange"

        else:
            status = "Danger"
            color = "red"

        html += f"""
        <div style='border:1px solid black;
                    padding:15px;
                    margin:10px;'>
            <h2>{river["name"]}</h2>
            <p>Water Level: {river["level"]} cm</p>
            <p style='color:{color};'><b>{status}</b></p>
        </div>
        """

    return html


if __name__ == "__main__":
    app.run(debug=True)