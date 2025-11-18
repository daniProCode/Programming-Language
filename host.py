from flask import Flask
from flask import render_template
from flask import request
import A4
import json


app = Flask(__name__)


# def run(blockchain):
#     global block
#     block = blockchain
#     app.run(host='127.0.0.1', port=5000)

@app.route('/', methods=['POST', 'GET'])

# def full_chain():
#     global block
#     response = {
#         'chain':block.chain,
#         'length' : len(block.chain)
#     }
#     pass

def index():
    if request.method == 'POST':
        borrower = request.form.get('borrower')
        lender = request.form.get('lender')
        amount = request.form.get('amount')

        
    return render_template('ind.html')

# TODO Make sure the site printsout the blockchain (only names of the blocks)
@app.route('/checking')
def check():
    chain = A4.blocks
    return render_template('ind.html', chain_list=chain.keys())


if __name__ == '__main__':
    app.run(debug=True)

