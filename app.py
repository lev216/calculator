from flask import Flask, request, jsonify
import calculator

app = Flask(__name__)
error = "Numbers should be provided!"

@app.route('/add', methods=['GET'])
def add():
    try:
        first = request.args.get('first', type=int)
        second = request.args.get('second', type=int)
        return jsonify(sum=calculator.add(first, second))
    except (ValueError, TypeError):
        return jsonify(error=error), 400

@app.route('/subtract', methods=['GET'])
def subtract():
    try:
        first = request.args.get('first', type=int)
        second = request.args.get('second', type=int)
        return jsonify(dif=calculator.subtract(first, second))
    except (ValueError, TypeError):
        return jsonify(error=error), 400

@app.route('/multiply', methods=['GET'])
def multiply():
    try:
        first = request.args.get('first', type=int)
        second = request.args.get('second', type=int)
        return jsonify(mult=calculator.multiply(first, second))
    except (ValueError, TypeError):
        return jsonify(error=error), 400

@app.route('/divide', methods=['GET'])
def divide():
    try:
        first = request.args.get('first', type=int)
        second = request.args.get('second', type=int)
        if second != 0:
            return jsonify(div=calculator.divide(first, second))
        else:
            return jsonify(error="The second number shouldn't be zero!"), 400
    except (ValueError, TypeError):
        return jsonify(error=error), 400

if __name__ == '__main__':
    app.run()
