
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory user storage
users = [
    {"id": 1, "name": "Pranav"},
    {"id": 2, "name": "Alex"},
    {"id": 3, "name": "Sam"}
]

# Generate the next available ID
def get_next_id():
    return max((user["id"] for user in users), default=0) + 1


# HOME ROUTE
@app.route("/")
def home():
    return "Welcome to our DevSecOps Lab!"


# GET ALL USERS
@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# CREATE A USER
@app.route("/api/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("name"), str):
        return jsonify({"error": "A valid name is required"}), 400

    name = data["name"].strip()

    if not name:
        return jsonify({"error": "Name cannot be empty"}), 400

    new_user = {
        "id": get_next_id(),
        "name": name
    }

    users.append(new_user)

    return jsonify(new_user), 201


# GET, UPDATE OR DELETE A SPECIFIC USER
@app.route("/api/users/<int:user_id>", methods=["GET", "PUT", "DELETE"])
def manage_user(user_id):

    user = next((u for u in users if u["id"] == user_id), None)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    # GET
    if request.method == "GET":
        return jsonify(user), 200

    # PUT
    elif request.method == "PUT":
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not isinstance(data.get("name"), str):
            return jsonify({"error": "A valid name is required"}), 400

        name = data["name"].strip()

        if not name:
            return jsonify({"error": "Name cannot be empty"}), 400

        user["name"] = name

        return jsonify(user), 200

    # DELETE
    elif request.method == "DELETE":
        users.remove(user)

        return jsonify({"message": "User deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)
