from flask import Flask, render_template, request, jsonify
from llantas import algoritmo_a_estrella

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/calcular", methods=["POST"])
def calcular():

    data = request.json

    proveedores = data["proveedores"]

    tipos = data["tipos"]

    resultado = algoritmo_a_estrella(
        tipos,
        proveedores
    )

    return jsonify(resultado)

if __name__ == "__main__":

    import os

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        
    )
    
    
    
    