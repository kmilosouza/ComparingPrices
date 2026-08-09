from flask import Flask, render_template, request
from waitress import serve
from scripts.readData.readProductsFromPingoDoce import TransformPingoDoce
from pathlib import Path
import os 

ROOT_DIR = Path(__file__).parent.absolute()
STATIC_DIR = os.path.join(ROOT_DIR, "static")
print(STATIC_DIR)
app = Flask(__name__, static_folder=STATIC_DIR)

@app.route('/')
@app.route('/index')

def index():
    data = TransformPingoDoce()
    return render_template('index.html', products = data.products)



if __name__ == '__main__':
    serve(app, host="0.0.0.0", port=8080)