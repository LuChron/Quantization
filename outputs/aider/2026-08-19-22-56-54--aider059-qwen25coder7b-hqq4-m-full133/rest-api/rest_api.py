from flask import Flask, request, jsonify

app = Flask(__name__)

class RestAPI:
    def __init__(self, database=None):
        self.database = database if database else {}

    def get(self, url):
        if url == '/users':
            users = request.args.getlist('users')
            if users:
                return {'users': sorted([self.database.get(user, {}) for user in users], key=lambda x: x.get('name', ''))}
            else:
                return {'users': sorted(list(self.database.values()), key=lambda x: x.get('name', ''))}
        elif url == '/iou':
            lender = request.args.get('lender')
            borrower = request.args.get('borrower')
            amount = request.args.get('amount')

            if lender and borrower and amount:
                lender = lender.strip()
                borrower = borrower.strip()
                amount = float(amount)

                if lender not in self.database:
                    self.database[lender] = {'name': lender, 'owes': {}, 'owed_by': {}, 'balance': 0}

                if borrower not in self.database:
                    self.database[borrower] = {'name': borrower, 'owes': {}, 'owed_by': {}, 'balance': 0}

                self.database[lender]['owes'][borrower] = self.database[lender].get('owes', {}).get(borrower, 0) + amount
                self.database[borrower]['owed_by'][lender] = self.database[borrower].get('owed_by', {}).get(lender, 0) + amount

                self.database[lender]['balance'] += amount
                self.database[borrower]['balance'] -= amount

                return {'users': sorted([self.database[lender], self.database[borrower]], key=lambda x: x.get('name', ''))}
        else:
            return {"error": "Invalid endpoint"}, 404

    def post(self, url):
        if url == '/add':
            user_name = request.form.get('user')
            if user_name:
                if user_name not in self.database:
                    self.database[user_name] = {'name': user_name, 'owes': {}, 'owed_by': {}, 'balance': 0}
                    return self.database[user_name]
                else:
                    return {"error": "User already exists"}, 400
        elif url == '/iou':
            lender = request.form.get('lender')
            borrower = request.form.get('borrower')
            amount = request.form.get('amount')

            if lender and borrower and amount:
                lender = lender.strip()
                borrower = borrower.strip()
                amount = float(amount)

                if lender not in self.database:
                    self.database[lender] = {'name': lender, 'owes': {}, 'owed_by': {}, 'balance': 0}

                if borrower not in self.database:
                    self.database[borrower] = {'name': borrower, 'owes': {}, 'owed_by': {}, 'balance': 0}

                self.database[lender]['owes'][borrower] = self.database[lender].get('owes', {}).get(borrower, 0) + amount
                self.database[borrower]['owed_by'][lender] = self.database[borrower].get('owed_by', {}).get(lender, 0) + amount

                self.database[lender]['balance'] += amount
                self.database[borrower]['balance'] -= amount

                return {'users': sorted([self.database[lender], self.database[borrower]], key=lambda x: x.get('name', ''))}
        else:
            return {"error": "Invalid endpoint"}, 404

@app.route('/api/<url>', methods=['GET'])
def handle_get(url):
    api_instance = RestAPI()
    result = api_instance.get(url)
    return jsonify(result)

@app.route('/api/<url>', methods=['POST'])
def handle_post(url):
    api_instance = RestAPI()
    result = api_instance.post(url)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
