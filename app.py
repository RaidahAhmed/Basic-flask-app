# import statement
from flask import Flask

app = Flask(__name__)


@app.route('/',)
def home():
    return '<h1>Flask Mastery Series</h1>'


@app.route('/my_name')
def my_name():
    return '<h2>RAIDAH</h2>'

if __name__ == '__main__':
    app.run(debug=True)
