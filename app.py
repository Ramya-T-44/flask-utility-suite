from flask import Flask, render_template
app=Flask(__name__)
@app.route('/welcome')
def welcome():
    return "Welcome to <big>PPT</big> class"
@app.route('/')
def home():
    return render_template(home.html)
if __name__ == '__main__':
    app.run(debug=True)
