from flask import Flask , render_template, request

fls=Flask(__name__)

@fls.route("/")
def login():
    return render_template("login.html")

@fls.route("/submit", methods=["POST"])
def submit():
    username=request.form.get("username")
    password=request.form.get("password")


    valid_user={
        'admin':'123',
        'sanjan123':'pass',
        'rathore':'ram'
    }

    if username in valid_user and password== valid_user[username]:
        return render_template("welcome.html",name=username)

    
    else:
        return "Invalid credentials"