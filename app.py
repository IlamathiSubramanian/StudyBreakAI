from flask import Flask, render_template, request
import pickle

app = Flask(__name__)


try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return "Model file (model.pkl) not found. Please run train_model.py first.", 500
        
    try:
        
        study_hours = float(request.form["study_hours"])
        concentration = int(request.form["concentration"])
        fatigue = int(request.form["fatigue"])
        
        
        prediction = model.predict([[study_hours, concentration, fatigue]])[0]
        
        
        if prediction == 1:
            result_text = "Take a Break"
            advice = "Your fatigue level is high or focus is dropping. Grab a glass of water, stretch, or walk around for 10 minutes!"
            recommend_break = True
        else:
            result_text = "Continue Studying"
            advice = "You are in a good flow state! Keep up the great work, but check in on how you feel later."
            recommend_break = False
            
        return render_template(
            "result.html", 
            result=result_text, 
            advice=advice, 
            recommend_break=recommend_break,
            study_hours=study_hours,
            concentration=concentration,
            fatigue=fatigue
        )
    except Exception as e:
        return f"Error during prediction: {str(e)}", 400

if __name__ == "__main__":
    app.run(debug=True)
