from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

API_KEY = "eb103b2028e10500a1b067a5505a97f2"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/weather/<city>')
def weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True)