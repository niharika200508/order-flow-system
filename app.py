from flask import Flask, render_template, request, redirect, session, jsonify
import json
import os
import joblib

app = Flask(__name__)
app.secret_key = "secret123"

USERS_FILE = "users.json"
DEVICES_FILE = "devices.json"

# Load ML model
model = joblib.load("train_fault_random_forest_model.pkl")


# ---------- JSON helpers ----------

def load_json(file):

    if not os.path.exists(file):
        return {}

    with open(file,"r") as f:
        return json.load(f)


def save_json(file,data):

    with open(file,"w") as f:
        json.dump(data,f,indent=4)


# ---------- LOGIN ----------

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        users = load_json(USERS_FILE)

        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username]["password"] == password:

            session["user"] = username
            return redirect("/dashboard")

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ---------- REGISTER ----------

@app.route("/register",methods=["GET","POST"])
def register():

    if request.method=="POST":

        users=load_json(USERS_FILE)

        username=request.form["username"]
        password=request.form["password"]

        if username in users:
            return "User already exists"

        users[username]={"password":password}

        save_json(USERS_FILE,users)

        return redirect("/")

    return render_template("register.html")


# ---------- LOGOUT ----------

@app.route("/logout")
def logout():

    session.pop("user",None)

    return redirect("/")


# ---------- DASHBOARD ----------

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html")


# ---------- UPDATE SENSOR DATA ----------

@app.route("/update",methods=["GET","POST"])
def update_device():

    devices=load_json(DEVICES_FILE)

    # GET request (URL)
    if request.method=="GET":

        device_id=request.args.get("device_id")
        temperature=float(request.args.get("temperature"))
        vibration=float(request.args.get("vibration"))

    # POST request (JSON)
    else:

        data=request.get_json()

        device_id=data["device_id"]
        temperature=float(data["temperature"])
        vibration=float(data["vibration"])


    # ---------- ML Prediction ----------

    sample=[[temperature,vibration]]

    prediction=model.predict(sample)[0]
    probability=model.predict_proba(sample)[0][1]

    probability=round(probability*100,2)

    devices[device_id]={
        "temperature":temperature,
        "vibration":vibration,
        "fault_prediction":int(prediction),
        "fault_probability":probability
    }

    save_json(DEVICES_FILE,devices)

    return jsonify({
        "device":device_id,
        "temperature":temperature,
        "vibration":vibration,
        "fault_prediction":int(prediction),
        "fault_probability":probability
    })


# ---------- GET DEVICES ----------

@app.route("/devices")
def get_devices():

    return jsonify(load_json(DEVICES_FILE))


# ---------- RUN ----------

if __name__=="__main__":

    app.run(host="0.0.0.0",port=5000)