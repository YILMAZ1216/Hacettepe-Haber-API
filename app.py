from flask import Flask, jsonify
from flask_cors import CORS # Bu satırı ekle
from scraper import haberleri_getir

app = Flask(__name__)
CORS(app) # Bu satırı ekle (API'yi dışarıya açar)

@app.route('/api/haberler', methods=['GET'])
def haberler_api():
    veriler = haberleri_getir()
    return jsonify(veriler)

if __name__ == '__main__':
    app.run(debug=True)
