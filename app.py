from flask import Flask, render_template, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("water_model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    DO  = float(request.form['DO'])
    COD = float(request.form['COD'])
    rec = int(request.form['recirculation'])

    result   = model.predict([[DO, COD, rec]])
    required = int(result[0])
    remaining = max(0, required - rec)

    return jsonify({
        'required':  required,
        'remaining': remaining,
        'completed': rec
    })

if __name__ == '__main__':
    app.run(debug=True)