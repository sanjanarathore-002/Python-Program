from flask import Flask, render_template

appp = Flask(__name__)

@appp.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    appp.run(debug=True)
