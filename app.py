from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None
    error = None

    if request.method == 'POST':

        amount = float(request.form['amount'])

        from_currency = request.form['from_currency']

        to_currency = request.form['to_currency']

        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"

        response = requests.get(url)

        data = response.json()

        if "rates" in data:

            rate = data["rates"].get(to_currency)

            result = round(amount * rate, 2)

        else:

            error = "Unable to fetch exchange rates"

    return render_template('index.html',
                           result=result,
                           error=error)

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0",
            port=port,
            debug=True)