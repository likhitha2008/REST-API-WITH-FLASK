from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Likhitha"},
    {"id": 2, "name": "Harika"}
]

# GET
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# POST
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    users.append(data)
    return jsonify({"message": "User added"}), 201

# PUT
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    for user in users:
        if user["id"] == user_id:
            user["name"] = request.json["name"]
            return jsonify({"message": "User updated"})
    return jsonify({"message": "User not found"}), 404

# DELETE
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted"})
    return jsonify({"message": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)