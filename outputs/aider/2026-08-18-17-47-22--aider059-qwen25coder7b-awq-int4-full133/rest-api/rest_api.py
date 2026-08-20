class RestAPI:
    def __init__(self, database=None):
        self.database = database if database else {}

    def get(self, url, payload=None):
        if url == '/users':
            users = payload.get('users', [])
            return {'users': sorted([self.database[user] for user in users if user in self.database], key=lambda x: x['name'])}
        elif url == '/iou':
            lender = payload.get('lender')
            borrower = payload.get('borrower')
            amount = payload.get('amount')
            if lender and borrower and amount:
                self._update_iou(lender, borrower, amount)
                return {'users': sorted([self.database[lender], self.database[borrower]], key=lambda x: x['name'])}
        return {'error': 'Invalid request'}

    def post(self, url, payload=None):
        if isinstance(payload, str):
            payload = eval(payload)  # This is dangerous and should be avoided in production code

        if url == '/add':
            user = payload.get('user')
            if user:
                if user not in self.database:
                    self.database[user] = {
                        'name': user,
                        'owes': {},
                        'owed_by': {},
                        'balance': 0.0
                    }
                return self.database[user]
        elif url == '/iou':
            lender = payload.get('lender')
            borrower = payload.get('borrower')
            amount = payload.get('amount')
            if lender and borrower and amount:
                self._update_iou(lender, borrower, amount)
                return {'users': sorted([self.database[lender], self.database[borrower]], key=lambda x: x['name'])}
        return {'error': 'Invalid request'}

    def _update_iou(self, lender, borrower, amount):
        if lender not in self.database:
            self.database[lender] = {
                'name': lender,
                'owes': {},
                'owed_by': {},
                'balance': 0.0
            }
        if borrower not in self.database:
            self.database[borrower] = {
                'name': borrower,
                'owes': {},
                'owed_by': {},
                'balance': 0.0
            }

        if borrower in self.database[lender]['owes']:
            self.database[lender]['owes'][borrower] += amount
        else:
            self.database[lender]['owes'][borrower] = amount

        if lender in self.database[borrower]['owed_by']:
            self.database[borrower]['owed_by'][lender] += amount
        else:
            self.database[borrower]['owed_by'][lender] = amount

        self.database[lender]['balance'] += amount
        self.database[borrower]['balance'] -= amount
