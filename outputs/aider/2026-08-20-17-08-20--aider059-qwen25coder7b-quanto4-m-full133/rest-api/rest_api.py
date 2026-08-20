from flask import Flask, request, jsonify

app = Flask(__name__)

class User:
    def __init__(self, name):
        self.name = name
        self.iou = {}

@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    user = User(data['name'])
    app.users[data['name']] = user
    return jsonify({'message': f'User {data["name"]} added successfully'}), 201

@app.route('/iou/<string:user1>/<string:user2>', methods=['POST'])
def record_iou(user1, user2):
    data = request.get_json()
    amount = data['amount']
    app.users[user1].iou[user2] = amount
    app.users[user2].iou[user1] = -amount
    return jsonify({'message': f'IoU recorded between {user1} and {user2} successfully'}), 201

@app.route('/iou/<string:user1>/<string:user2>', methods=['GET'])
def get_iou(user1, user2):
    if user1 in app.users and user2 in app.users:
        amount = app.users[user1].iou.get(user2, 0)
        return jsonify({'iou': amount}), 200
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.users = {}
    app.run(debug=True)
