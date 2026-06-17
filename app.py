from flask import Flask ,request
app=Flask(__name__)
@app.route("/")
def home():
    return 'This is acoder And This is my first flask app  Hello user! This is my first flask app'

@app.route("/about")
def about():
    return "This is a about section"

@app.route("/contact")
def contact():
    return "this is a contact section"


@app.route("/submit",methods=["GET","POST"])
def submit():
    if request.method=="POST":
        return "You send data"
    else:
        return "Only viewing the form"



if __name__ == '__main__':
    app.run(debug=True)