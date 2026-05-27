from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Говорим Flask искать шаблоны и статику в корне
app = Flask(__name__, 
            template_folder='.',     # шаблоны в корне
            static_folder='.')       # статика в корне

@app.route('/')
def home():
    # index.html лежит прямо в корне
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
else:
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)