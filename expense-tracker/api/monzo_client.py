import requests

class MonzoClient:
    def __init__(self, access_token):
        self.base_url = "https://api.monzo.com"
        self.access_token = access_token

    def get_accounts(self):
        headers = {"Authorization": f"Bearer {self.access_token}"}
        r = requests.get(f"{self.base_url}/accounts", headers=headers)
        print("Monzo /accounts response:", r.status_code, r.text)  # 👈 debug line
        return r.json()

# Transactions
    def get_transactions(self, account_id, limit=50):
        headers = {"Authorization": f"Bearer {self.access_token}"}
        r = requests.get(f"{self.base_url}/transactions?account_id={account_id}&limit={limit}", headers=headers)
        return r.json()
