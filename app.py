from flask import Flask, request, jsonify
from flask_cors import CORS
from generator import generate_site_plan

app = Flask(__name__)
CORS(app)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json() or {}
    prompt = data.get('prompt','5100 sqft retail')
    geojson, svg = generate_site_plan(prompt, data.get('address'))
    return jsonify({'geojson': geojson, 'svg': svg})

@app.route('/')
def home():
    return jsonify({'status':'SiteFit backend running'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
