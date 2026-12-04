 
from flask import Flask, request, jsonify
 
app = Flask(__name__)
 
# Store users temporarily
users = {}
 
# Home page
@app.route("/")
def home():
    return "Welcome to User Management App!"
 
# Add a user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
 
    user_id = data["id"]
    name = data["name"]
 
    users[user_id] = name
 
    return jsonify({"message": "User added successfully"})
 
# Get a user
@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    if user_id in users:
        return jsonify({
            "id": user_id,
            "name": users[user_id]
        })
 
    return jsonify({"message": "User not found"}), 404
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
 
