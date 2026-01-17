# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Uruchamianie strony z treścią
@app.route('/')
def index():
    return render_template('index.html')


# Umiejętności dynamiczne
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_www = request.form.get('button_www')
    button_sql = request.form.get('button_sql')
    return render_template('index.html', button_python=button_python, button_discord=button_discord, 
                        button_www=button_www, button_sql=button_sql )


if __name__ == "__main__":
    app.run(debug=True)
