from flask import Flask, request, render_template
import pickle

app = Flask(__name__)


try:
    model = pickle.load(open('classifier.pkl', 'rb'))
    ferti = pickle.load(open('fertilizer.pkl', 'rb'))
except Exception as e:
    model = None
    ferti = None
    print(f"Error loading models: {e}")

@app.route('/')
def home():
    return render_template('plantindex.html')

@app.route('/Model1')
def Model1():
    return render_template('Model1.html')

@app.route('/Detail')
def Detail():
    return render_template('Detail.html')

@app.route('/predict', methods=['POST'])
def predict():
    
    if model is None or ferti is None:
        return render_template('Model1.html', x='Models are not loaded properly. Please check the server logs.')

    try:
        
        temp = request.form.get('temp')
        humi = request.form.get('humid')
        mois = request.form.get('mois')
        soil = request.form.get('soil')
        crop = request.form.get('crop')
        nitro = request.form.get('nitro')
        pota = request.form.get('pota')
        phosp = request.form.get('phos')
                                                
        inputs = [temp, humi, mois, soil, crop, nitro, pota, phosp]
        if None in inputs or not all(val.isdigit() for val in inputs):
            return render_template('Model1.html', x='Invalid input. Please provide numeric values for all fields.')

        
        input_data = [int(val) for val in inputs]
        
        
        prediction = model.predict([input_data])
        result = ferti.classes_[prediction[0]]

        return render_template('Model1.html', x=result)
    
    except Exception as e:
        return render_template('Model1.html', x=f'An error occurred: {e}')

if __name__ == "__main__":
    app.run(debug=True)
