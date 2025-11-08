from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/random')
def random_number():
    """Return a random integer between 1 and 10 as JSON."""
    n = random.randint(1, 10)
    return jsonify(value=n)


if __name__ == '__main__':
    # For local development only. Use a WSGI server for production.
    app.run(debug=True)
