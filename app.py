from flask import Flask , request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Home Page"

@app.route('/about')
def about():
    return "About Page"

@app.route('/contact')
def contact():
    return "Contact Page"
students = [
    {"id": 1, "name": "Abhishek"},
    {"id": 2, "name": "Rahul"}
]
@app.route('/login',methods=['GET', 'POST']) 
def login(): 
    if request.method =="POST": 
        username = request.form.get('username') 
        return f"welcome {username}!" 
    return ''' <form method="POST"> <input name="username" placeholder="Username"> <button type="submit">Login</button> </form>'''
@app.route('/api/students')
def get_students():
    return jsonify(students)
@app.route('/user/<name>')
def user(name):
    return f"Hello, {name}!"

if __name__ == '__main__':
    app.run(debug=True)