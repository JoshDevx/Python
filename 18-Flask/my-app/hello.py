from flask import Flask


app = Flask(__name__) 


@app.route('/')
def index():
    return '<h1>Pagina de inicio</h1>'


@app.route('/hello/<string:name>/<int:edad>')
def hello(name, edad):
    return f"<h2>Hola {name}, tu edad es {edad}!</h2>"


