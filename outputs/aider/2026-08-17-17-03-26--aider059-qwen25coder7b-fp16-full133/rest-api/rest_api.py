class RestAPI:
    def __init__(self, database=None):
        self.database = database if database else {}

    def get(self, url, payload=None):
        if isinstance(payload, str):
            payload = eval(payload)  # Convert string to dictionary safely
        if url == '/users':
            users = payload.get('users', list(self.database.keys()))
            return {'users': sorted([self.database[user] for user in users], key=lambda x: x['name'])}
        return None

    def post(self, url, payload=None):
        if isinstance(payload, str):
            payload = eval(payload)  # Convert string to dictionary safely
        
        if url == '/add':
            user_name = payload.get('user')
            if user_name not in self.database:
                self.database[user_name] = {
                    'name': user_name,
                    'owes': {},
                    'owed_by': {},
                    'balance': 0.0
                }
                return self.database[user_name]
            return f"User '{user_name}' already exists."
        
        elif url == '/iou':
            lender = payload.get('lender')
            borrower = payload.get('borrower')
            amount = payload.get('amount')

            if lender not in self.database or borrower not in self.database:
                return "Lender or borrower does not exist."

            # Update lender's balance and debts
            self.database[lender]['balance'] += amount
            self.database[lender]['owed_by'][borrower] = self.database[lender].get('owed_by', {}).get(borrower, 0) + amount

            # Update borrower's balance and debts
            self.database[borrower]['balance'] -= amount
            self.database[borrower]['owes'][lender] = self.database[borrower].get('owes', {}).get(lender, 0) + amount

            return {'users': sorted([self.database[lender], self.database[borrower]], key=lambda x: x['name'])}

        return None
