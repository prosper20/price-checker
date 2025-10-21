from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from db.database import lookup_product_by_barcode

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/lookup')
def lookup():
    barcode = request.args.get('barcode')
    if not barcode:
        return jsonify({"error": "No barcode provided"}), 400

    product = lookup_product_by_barcode(barcode)
    if product:
        return jsonify({
            "name": product["name"],
            "description": product["description"] or "",
            "price": product["price"]
        })
    else:
        return jsonify({"error": "Product not found"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
