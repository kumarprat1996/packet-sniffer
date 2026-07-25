from flask import Flask, request
from ui import stylish_ui

app = Flask(__name__)

#To send information to the webpage
@app.route('/')
def loginPage():
    content="""
<h1>Hotel Decent Wifi</h1>
<form action="/login" method="post">
    Username: <input type="text" name="username">
    Password: <input type="password" name="password">
    <input type="submit" value="Login">
</form>

"""
    return stylish_ui(content)

#To receive information from the webpage
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get("username")
    return stylish_ui(f"Successfully logged in as: <b>{username}</b>")


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True) # The arguments exposes our app to any device on the network