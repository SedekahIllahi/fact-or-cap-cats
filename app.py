from flask import Flask, render_template, jsonify
import generator as gen

app = Flask(__name__)

cat_fact_generator = gen.FactGenerator()

@app.route('/')
def index():
    """Serves the main HTML page."""
    return render_template('index.html')

@app.route('/fact')
def get_fact():
    """
    The API endpoint our frontend will call.
    It uses our generator to get a random fact and returns it as JSON.
    """
    fact_data = cat_fact_generator.get_random_fact()
    return jsonify(fact_data)

if __name__ == '__main__':
    app.run(debug=True)