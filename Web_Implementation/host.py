from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import A4
import re
import os


app = Flask(__name__)
app.secret_key = "1234"

def nameValidation(name):
    return bool(re.fullmatch(r"[A-Za-z\s\-']+", name))  



@app.route('/', methods=['POST', 'GET'])
def index():
    command_history = []
    output = ""
    if request.method == 'POST':
        code = request.form.get('code', "")

        if code:
            try:
                output = A4.main(code.strip())
                command_history.append(output)

            except Exception as e:
                output = f"Error: {e}"

    flash(output)
    A4.blocks = {}
    A4.blockchain = A4.Blockchain()
                 
    return render_template('index.html', output=output, command_history=command_history)


if __name__ == '__main__':
    app.run(debug=True)