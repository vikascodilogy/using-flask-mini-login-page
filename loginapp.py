from flask import Flask,request,redirect,url_for,session,Response
app=Flask(__name__)
app.secret_key="supersecret"



#Home page login page

@app.route("/",methods=["GET","POST"])
def login():
    if request.method =="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        
        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response("In_valid credentials. Try again", mimetype="text/plain")   #text/html
        
        
    return '''
        <h2>Login page </h2>
        <form method = "POST" > 
            Username:<input type='text' name='username'></input> <br>
            Password:<input type='text' name='password'></input> <br>
            <input type="submit" value="Login">
        </form>

'''



#welcome page after login
@app.route("/welcome")
def welcome():
    if 'user' in session:
        return f'''
        <h2>Welcom,{session['user']}!</h2>
        <a href={url_for('logout')}>Logout</a>
    '''
    return redirect(url_for("login"))


#logout route
@app.route("/logout")
def logout():
    session.pop("user", None)  #session["user"]="vikas"
    return redirect(url_for("login"))




if __name__ == '__main__':
    app.run(debug=True)