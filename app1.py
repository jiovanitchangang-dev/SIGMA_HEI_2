from flask import Flask,request, jsonify
app = Flask("JIOVANI")
@app.route("/")
def home():
 return "Hello, Flask!"

@app.route("/users")
def get_users():
 return f"Liste des utilisateurs"

@app.route("/users/<int:user_id>")
def get_user(user_id):
 return f"User number {user_id}"

@app.route("/users", methods=["POST"])
def create_user():
        return "Utilisateur créé"

@app.route("/data", methods=["POST"])
def receive_data():
 content = request.json
 return jsonify({
 "message": "Données reçues",
 "data": content
 }), 201

if __name__ == "__main__":
 app.run(debug=True)