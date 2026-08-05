what is virtual environement?
it helps to segrigate multiple projects with multiple version.
to download the virtual environment go to git-bash in tee terminal and then python -m venv flask-env
now to activate this virtual environment source flask-env/Scripts/activate
we use virtual environemt so that we can install many librabires ,differnet versions and now we install flask library in virtual environemt using pip install flask

What is pip freeze :- it shows the dependencies of the library
what is requrements.txt:- in this  write all the  dependencies we libraries and then if we 
# pip install -r requirements.txt 
if we install the requriements.txt if anyone other wants to install all the dependecy libraries it help them to install at a time instrad of manually.

# Routing:- 
It maps URL to the view function(it means that we write in argument and then see the function inside the route). 
Every route accept a get method bydefualt.If we want another methods we have to write inside that route like  
# @app.route("/add",method=["GET","POST"])

We can return string,html , json file or redirect to the page .:-4 ways for returning in any function.
When to return json in flask:-when we want to use api
when to return html in flask:- when we want to use it in web pages.
when to return redirect:- when we want to reidirect to the same page.

What are static files:- css,javascript (like files,images )files are static files to save the static files we make a folder of static 
-- it is mandatory to make a static folder for the static files 


# Dynamic URL:-
It has a variable it changes according to the resources for e.g.expense/1


# Templetes:-
- These are HTML files for this we have to make a template folder to write all the html files .
In this therer is a base templete that is used if there is common in the all the html files we write in this so that we can reuse this base file in all.

# Jinja :- flask uses this for the templating propose.

from flask import Flask,request,url_for,redirect,jsonify,render_template  #url_for is used to fetch the url
#here redirect is a function used to redirect to the page
#here jsonify is used when we want to return the output in json format.
#render is used to take the html file from the folders templates.

@app.route('/expenses/<int:expense_id>')  # it is dynamic url  and this whole is called url converter #for string write string: ,for float write float instead of int we have to give the datatype if we have to use path use path /files/a/b/c these are not string

@app.route('/expenses/<int:expense_id>/delete',methods=["GET","POST"]) # for html we use POST ,GET in api we use all GET,POST,DELETE

if __name__=="__main__":
    app.run(debug=True)   # debug =True means it keeps on watching the python file we can change anything in python file then it reload automatically and handles error  .debug =True for the developer.

$ python -c "import secrets; print(secrets.token_hex(32))":-to make a manual secret key we use this command in bash in terminal . 

project,test,mock interview
flask app ,db,docker containers deploy on render


__pycache__:- it is automatically make a pycache folder when we import the module in this we have imported the module forms.py.The module that are imported the pycache folder as we import and it .pyc compile the code first in this .

--When we run a code of python it converted into byte code by compiler and then interpreter into mschine code and then we get output
--The compliler only see the syntax and indentation error is checked.
--Interpreter:- It executes the code line-by-line.


-- in this for authentication we use in login ,register there is session created 
and we have logout it will clear the session.

--Hashing:- A plain text string is converted into alphanumeric string of fixed length.It has a internal function hash that calculates and converts into a user is not able to read the plain text.THe advantage is encryption and it is one way communication . It means we can convert the plain into the alphanumric string but nit vice versa.It is irreversible.It is very good way to store the password .


# What is session?
session is the way of remember the user.Each request can be independent.The flask stores the seesion in single cookie.

# What is cookie?
it is small data that stores the entire session.server sends the cookie to the browser and browser stores it and the browser uses that session for user authentication.To make the browser to remember the user.


# For databsae:- We use SQLAlchemy:- we use flask with python class and then we interact with DB that is called ORM(Object-Relational Mapping )
we need to run command:- pip install Flask-SQLAlchemy  
For this we want to install a library inside the virtual env.  if we want to add the new dependencies  in requirements.txt pip install -r requirements.txt
for email-vaildator:- pip install email-validator 
for env file:-pip install python-dotenv
for flask :-pip install flask 
for virtual envir:-python -m venv  install flask-env 
to activate the virtual env:-flask-env/Scripts/activate  
to see all the dependencies or libraries required:-pip freeze  
app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///expense.db"
here 3/// means to the root directory in the main folder

# What are models?
--models are python classes that are used to configure the database.

# What is deployment? 