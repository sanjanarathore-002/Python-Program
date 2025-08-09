# print("hello world ")

import pyjokes
joke= pyjokes.get_joke()
print(joke)

"""
so thanks that was my program  andther
 line yet another line 

"""


# from flask import Flask,request
# app=Flask(__name__)

# @app.route("/")
# def home():
#     return "Hello user ! This my First flask appp"

# @app.route("/about")
# def about():
#     return "this is about us page"

# @app.route("/contact")
# def contact():
#     return "this is contact us page"

# @app.route("/submit", methods=["GET","POST"])
# def sumbit():
#     if request.method == "POST":
#         return "You data sent!"
#     else:
#         return "you are just viewing the from"