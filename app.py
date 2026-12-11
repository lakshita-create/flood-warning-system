from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    rivers = [
        {
            "name": "River A",
            "level": 20,
            "rainfall": 5
        },
        {
            "name": "River B",
            "level": 40,
            "rainfall": 12
        },
        {
            "name": "River C",
            "level": 60,
            "rainfall": 20
        },
        {
            "name": "River D",
            "level": 80,
            "rainfall": 32
        },
        {
            "name": "River E",
            "level": 95,
            "rainfall": 45
        }
    ]

    for river in rivers:

        level = river["level"]

        river["rise_rate"] = 10

        if level < 30:
            river["status"] = "Normal"
            river["color"] = "green"
            river["message"] = "Water level is safe."

        elif level < 50:
            river["status"] = "Watch"
            river["color"] = "blue"
            river["message"] = "River level increasing."

        elif level < 75:
            river["status"] = "Warning"
            river["color"] = "orange"
            river["message"] = "High water level detected."

        else:
            river["status"] = "Danger"
            river["color"] = "red"
            river["message"] = "Flood risk is high."

    return render_template("index.html", rivers=rivers)

if __name__ == "__main__":
    app.run(debug=True)