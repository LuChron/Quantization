import unittest
from rest_api import RestAPI

class RestApiTest(unittest.TestCase):
    def setUp(self):
        self.api = RestAPI()

    def test_add_user(self):
        payload = {'user': 'Alice'}
        response = self.api.post("/add", payload)
        self.assertEqual(response['name'], 'Alice')

    def test_borrower_has_negative_balance(self):
        self.api.post("/add", {'user': 'Alice'})
        self.api.post("/add", {'user': 'Bob'})
        payload = {'lender': 'Alice', 'borrower': 'Bob', 'amount': 10.0}
        response = self.api.post("/iou", payload)
        self.assertLess(response['users'][1]['balance'], 0)

    def test_both_users_have_0_balance(self):
        self.api.post("/add", {'user': 'Alice'})
        self.api.post("/add", {'user': 'Bob'})
        payload = {'lender': 'Alice', 'borrower': 'Bob', 'amount': 10.0}
        response = self.api.post("/iou", payload)
        self.assertEqual(response['users'][0]['balance'], 0)
        self.assertEqual(response['users'][1]['balance'], -10.0)

    def test_get_single_user(self):
        self.api.post("/add", {'user': 'Alice'})
        payload = {'users': ['Alice']}
        response = self.api.get("/users", payload)
        self.assertEqual(response['users'][0]['name'], 'Alice')

if __name__ == '__main__':
    unittest.main()
