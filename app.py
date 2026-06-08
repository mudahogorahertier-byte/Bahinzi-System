import os
from flask import Flask, render_template, request, jsonify
import numpy as np
# Tubwire Flask ko dushaka gukoresha TensorFlow (Uzakoresha: pip install tensorflow flask)
# import tensorflow as tf 

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 1. DATABASE Y'AMAKURU YA RAB
RAB_DATABASE = {
    "Ibirayi_Imigoma": {
        "igihingwa": "Ibirayi", "indwara": "Imigoma (Late Blight)",
        "ibimenyetso": "Ibibara by'ikigina n'umukara ku mababi, biza cyane mu gihe cy'imvura.",
        "umuti": "Gutera imiti y'ifungisure nka Mancozeb (Dithane M45) cyangwa Ridomil."
    },
    "Igitoki_Kirabiranya": {
        "igihingwa": "Igitoki", "indwara": "Kirabiranya y'Ibitoki (BXW)",
        "ibimenyetso": "Amababi ahinduka umuhondo agapfa, umutumba uzamo amazi y'umuhondo.",
        "umuti": "Kurandura insina irwaye ukayihamba, gutema umutwe w'insina (male bud) n'isuku."
    },
    "Kizima": {
        "igihingwa": "Ibihingwa Byose", "indwara": "Nta ndwara yabonetse (Kizima)",
        "ibimenyetso": "Amababi n'imbuto bitoshye kandi bifite umutekano.",
        "umuti": "Gukomeza gukora isuku mu murima n'ifumbire."
    }
}

# 2. LOAD AI MODEL (Aha niho uzashyira model yawe watoje)
def load_my_ai_model():
    # Kuri AI nyayo uzasubiza ibi: return tf.keras.models.load_model('model_yange.h5')
    print("AI Model yafungutse neza!")
    return None

AI_MODEL = load_my_ai_model()

def process_and_predict(image_path):
    """
    Iyi function niyo ifata ifoto ikayihindura imibare (Array), ikayiha AI.
    """
    # KURI AI NYAYO:
    # img = tf.keras.preprocessing.image.load_img(image_path, target_size=(224, 224))
    # img_array = tf.keras.preprocessing.image.img_to_array(img) / 255.0
    # predictions = AI_MODEL.predict(np.expand_dims(img_array, axis=0))
    # class_idx = np.argmax(predictions)
    
    # KUGIRANGO TUGEREGEZE (Simulation): Irafata indwara imwe mu buryo bw'izina
    classes = ["Ibirayi_Imigoma", "Igitoki_Kirabiranya", "Kizima"]
    import random
    predicted_class = random.choice(classes)
    return RAB_DATABASE[predicted_class]

# 3. ROUTES Z'URUBUGA
@app.route('/')
def home():
    # Iri jambo rituma rya kadi rya HTML rifunguka
    return render_template_string(HTML_INTERFACE)

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "Nta foto yoherejwe"})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Nta foto yatoranyijwe"})
        
    if file:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)
        
        # Guhamagara AI gusesengura
        result = process_and_predict(file_path)
        return jsonify(result)

# 4. FRONTEND INTERFACE (HTML/JS) - Twashyize mu ijambo rya Python ngo byoroshe
from flask import render_template_string
HTML_INTERFACE = """
<!DOCTYPE html>
<html lang="rw">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Umuhinzi AI - RAB Guidance</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; margin: 0; padding: 20px; text-align: center; }
        .container { max-width: 600px; margin: auto; background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        h1 { color: #2e7d32; }
        .upload-btn { background-color: #2e7d32; color: white; padding: 12px 20px; border: none; border-radius: 6px; cursor: pointer; font-size: 16px; }
        .upload-btn:hover { background-color: #1b5e20; }
        #result { margin-top: 30px; padding: 20px; border-radius: 8px; display: none; text-align: left; background: #e8f5e9; }
        .label { font-weight: bold; color: #1b5e20; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌱 Umuhinzi AI Portal</h1>
        <p>Fata ifoto y'igihingwa cyo mu murima maze AI ikubwire indwara n'umuti ugenda na RAB.</p>
        
        <form id="uploadForm" enctype="multipart/form-data">
            <input type="file" id="imageInput" name="file" accept="image/*" required><br><br>
            <button type="submit" class="upload-btn">Sura Ifoto (Analyze)</button>
        </form>

        <div id="result">
            <h3>📋 Ibyavuye mu Isuzuma:</h3>
            <p><span class="label">Igihingwa:</span> <span id="resCrop"></span></p>
            <p><span class="label">Indwara:</span> <span id="resDisease"></span></p>
            <p><span class="label">Ibimenyetso:</span> <span id="resSymptoms"></span></p>
            <p><span class="label">Umuti & Inama (RAB):</span> <span id="resTreatment"></span></p>
        </div>
    </div>

    <script>
        document.getElementById('uploadForm').onsubmit = async (e) => {
            e.preventDefault();
            const formData = new FormData();
            formData.append('file', document.getElementById('imageInput').files[0]);

            const response = await fetch('/predict', { method: 'POST', body: formData });
            const data = await response.json();

            if(data.error) {
                alert(data.error);
            } else {
                document.getElementById('result').style.display = 'block';
                document.getElementById('resCrop').innerText = data.igihingwa;
                document.getElementById('resDisease').innerText = data.indwara;
                document.getElementById('resSymptoms').innerText = data.ibimenyetso;
                document.getElementById('resTreatment').innerText = data.umuti;
            }
        };
    </script>
</body>
</html>
"""

if __name__ == '__main__':
    app.run(debug=True, port=5000)
