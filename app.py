from flask import Flask, jsonify, request

app = Flask(__name__)

users = []      # in-memory storage
next_id = 1     # id for the next user

ALLOWED_ROLES = ("student", "admin", "instructor")


def find_user(user_id):
    """Return the user with the given id, or None if there is no such user."""
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def email_exists(email, exclude_id=None):
    """Check whether the email already belongs to another user."""
    for user in users:
        if user["email"].lower() == email.lower() and user["id"] != exclude_id:
            return True
    return False


def validate_user_data(data):
    """Return an error message if the data is invalid, otherwise None."""
    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    name = data.get("name")
    email = data.get("email")
    if not isinstance(name, str) or not name.strip() \
            or not isinstance(email, str) or not email.strip():
        return "Name and email are required"

    age = data.get("age")
    if age is not None and (not isinstance(age, int) or isinstance(age, bool)
                            or age < 0):
        return "Age must be a non-negative integer"

    role = data.get("role", "student")
    if role not in ALLOWED_ROLES:
        return "Role must be one of: " + ", ".join(ALLOWED_ROLES)

    return None


# CREATE
@app.route("/users", methods=["POST"])
def create_user():
    global next_id
    data = request.get_json(silent=True)

    error = validate_user_data(data)
    if error:
        return jsonify({"error": error}), 400
    if email_exists(data["email"]):
        return jsonify({"error": "Email already exists"}), 409

    user = {
        "id": next_id,
        "name": data["name"].strip(),
        "email": data["email"].strip(),
        "age": data.get("age"),
        "role": data.get("role", "student"),
    }
    users.append(user)
    next_id += 1
    return jsonify(user), 201


# READ (all)
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# READ (one)
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = find_user(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200


# UPDATE
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = find_user(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True)
    error = validate_user_data(data)
    if error:
        return jsonify({"error": error}), 400
    if email_exists(data["email"], exclude_id=user_id):
        return jsonify({"error": "Email already exists"}), 409

    user["name"] = data["name"].strip()
    user["email"] = data["email"].strip()
    user["age"] = data.get("age")
    user["role"] = data.get("role", "student")
    return jsonify(user), 200


# DELETE
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = find_user(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    users.remove(user)
    return jsonify({"message": "User deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)
