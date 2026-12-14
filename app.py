from flask import Flask, render_template
import random

app = Flask(__name__)  #Crear una instancia de la aplicación Flask

@app.route('/')
def index():
    
    nombre = "Manuel"
    frutas = ["pera", "manzana" , "uva"]
    nota = random.randint(1,5)
    
    return render_template('index.html', nombre=nombre, frutas = frutas, nota = nota)
    

app.run(debug=True)