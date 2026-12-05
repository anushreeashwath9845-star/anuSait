from flask import flask

app = flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>my first app</title>
    </head>
    <body>
        <h1>welcome to docker app</h1>
        <h1>h1 how are you!!!</h1>  
    <body>
     </html>
    """
    if __name__=="__main__":
        app.run(host = "0.0.0.0",port=5000)