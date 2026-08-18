class RestAPI:
    def __init__(self, database=None):
        self.users = {}

    def get(self, url, payload=None):
        if url == '/users':
            if isinstance(payload, dict) and 'users' in payload:
                requested_users = set(payload['users'])
                users_info = {user: self.users[user] for user in requested_users if user in self.users}
                return {'users': sorted(users_info.values(), key=lambda x: x['name'])}
            else:
                return {'users': sorted(self.users.values(), key=lambda x: x['name'])}
        elif url == '/iou':
            return {'users': sorted(self.users.values(), key=lambda x: x['name'])}

    def post(self, url, payload=None):
        if not isinstance(payload, dict):
            raise ValueError("Payload must be a dictionary")

        if url == '/add':
            if 'user' in payload and payload['user'] not in self.users:
                self.users[payload['user']] = {
                    'name': payload['user'],
                    'owes': {},
                    'owed_by': {},
                    'balance': 0.0
                }
                return self.users[payload['user']]
            else:
                raise ValueError("User already exists")
        elif url == '/iou':
            if 'lender' in payload and 'borrower' in payload and 'amount' in payload:
                lender = payload['lender']
                borrower = payload['borrower']
                amount = payload['amount']

                if lender not in self.users or borrower not in self.users:
                    raise ValueError("One or both users do not exist")

                # Update lender's balance
                self.users[lender]['owed_by'][borrower] = self.users[lender].get('owed_by', {}).get(borrower, 0) + amount
                self.users[lender]['balance'] += amount

                # Update borrower's balance
                self.users[borrower]['owes'][lender] = self.users[borrower].get('owes', {}).get(lender, 0) + amount
                self.users[borrower]['balance'] -= amount

                return {'users': sorted([self.users[lender], self.users[borrower]], key=lambda x: x['name'])}
            else:
                raise ValueError("Invalid payload for IOU creation")
        else:
            raise ValueError("Unsupported endpoint")
