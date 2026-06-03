from flask import Flask, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])   
def home():
    if request.method == "POST":
        sname = request.form.get("name")
        return redirect(url_for('about', name=sname))
    
    return '''
        <form method = "POST">
            <input name = "name" type = "text"> 
            <button type = "submit">Send</button>
        </form>
    '''


@app.route("/about")
def about():
    name = request.args.get("name", "Balla")
    return f"{name} gives chumu to daddy"


if __name__ == "__main__":
    app.run(debug=True)