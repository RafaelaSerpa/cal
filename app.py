from flask import Flask, request, jsonify
from calculadora import soma, subtracao, divisao, multiplicacao

app = Flask(__name__)

@app.route('/soma')
def rota_soma():
    a = request.args.get('a', type=float)
    b = request.args.get('b', type=float)
    if a is None or b is None:
        return jsonify(error="Parâmetros 'a' e 'b' são obrigatórios e devem ser números."), 400
    return jsonify(resultado=soma(a, b))

@app.route('/subtracao')
def rota_subtracao():
    a = request.args.get('a', type=float)
    b = request.args.get('b', type=float)
    if a is None or b is None:
        return jsonify(error="Parâmetros 'a' e 'b' são obrigatórios e devem ser números."), 400
    return jsonify(resultado=subtracao(a, b))

@app.route('/divisao')
def rota_divisao():
    a = request.args.get('a', type=float)
    b = request.args.get('b', type=float)
    if a is None or b is None:
        return jsonify(error="Parâmetros 'a' e 'b' são obrigatórios e devem ser números."), 400
    res = divisao(a, b)
    if res is None:
        return jsonify(error="Divisão por zero não é permitida."), 400
    return jsonify(resultado=res)

@app.route('/multiplicacao')
def rota_multiplicacao():
    a = request.args.get('a', type=float)
    b = request.args.get('b', type=float)
    if a is None or b is None:
        return jsonify(error="Parâmetros 'a' e 'b' são obrigatórios e devem ser números."), 400
    return jsonify(resultado=multiplicacao(a, b))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
