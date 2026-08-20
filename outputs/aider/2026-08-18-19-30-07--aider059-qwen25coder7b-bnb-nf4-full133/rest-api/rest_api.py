class RestAPI:
    def __init__(self, database=None):
        self.users = {}

    def get(self, url, payload=None):
        if url == '/users':
            if payload is None or 'users' not in payload:
                return {"users": list(self.users.keys())}
            else:
                requested_users = payload['users']
                filtered_users = {user: self.users[user] for user in requested_users if user in self.users}
                return {"users": sorted(filtered_users.values(), key=lambda x: x['name'])}

    def post(self, url, payload=None):
        if url == '/add':
            if payload is not None and 'user' in payload and payload['user'] not in self.users:
                new_user = {
                    "name": payload['user'],
                    "owes": {},
                    "owed_by": {},
                    "balance": 0.0
                }
                self.users[payload['user']] = new_user
                return new_user
            else:
                raise ValueError("User already exists or invalid payload")

        elif url == '/iou':
            if payload is not None and 'lender' in payload and 'borrower' in payload and 'amount' in payload:
                lender = payload['lender']
                borrower = payload['borrower']
                amount = payload['amount']

                if lender not in self.users or borrower not in self.users:
                    raise ValueError("One or both users do not exist")

                # Update lender's balance and debts
                self.users[lender]['balance'] += amount
                self.users[lender]['owes'][borrower] = self.users[lender].get('owes', {}).get(borrower, 0) + amount

                # Update borrower's balance and debts
                self.users[borrower]['balance'] -= amount
                self.users[borrower]['owed_by'][lender] = self.users[borrower].get('owed_by', {}).get(lender, 0) + amount

                # Return updated user information
                return {"users": sorted([self.users[lender], self.users[borrower]], key=lambda x: x['name'])}

            else:
                raise ValueError("Invalid payload")
