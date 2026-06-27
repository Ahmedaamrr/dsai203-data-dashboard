
from flask import Flask, jsonify, render_template
import pandas as pd




df = pd.read_csv("ama.csv")

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get-datachart")
def get_datachart():
    classes = df["Category"].value_counts().index
    values = df["Category"].value_counts().values

    data = []

    for i in range(len(classes)):
        data.append({"class": classes[i], "value": int(values[i])})

    return jsonify(data)
@app.route("/get-datatable")
def get_datatable():
    classes = df["Rating"].value_counts().index
    values = df["Rating"].value_counts().values

    datab = []

    for i in range(len(classes)):
        datab.append({"class": classes[i], "value": int(values[i])})

    return jsonify(datab)
@app.route("/get-datacharts")
def get_datacharts():
    classes = df["Availability"].value_counts().index
    values = df["Availability"].value_counts().values

    datan = []

    for i in range(len(classes)):
        datan.append({"class": classes[i], "value": int(values[i])})

    return jsonify(datan)
@app.route("/get-datacurved")
def get_datacurved():
    classes = df["Brand"].value_counts().index
    values = df["Brand"].value_counts().values

    datag = []

    for i in range(len(classes)):
        datag.append({"class": classes[i], "value": int(values[i])})

    return jsonify(datag)

if __name__ == "__main__":
    app.run(debug=True)


