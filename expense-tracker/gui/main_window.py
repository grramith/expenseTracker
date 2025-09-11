from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QLabel, QPushButton, QListWidget
from db.database import init_db, get_expenses, insert_transaction
from gui.forms import AddExpenseForm
from api.monzo_client import MonzoClient
from utils.config import MONZO_ACCESS_TOKEN
from gui.charts import ChartsWindow


# Main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Expense Tracker")
        self.resize(800, 600)

        layout = QVBoxLayout()

        self.expense_list = QListWidget()
        layout.addWidget(QLabel("Expenses"))
        layout.addWidget(self.expense_list)

        refresh_btn = QPushButton("Refresh Expenses")
        refresh_btn.clicked.connect(self.load_expenses)
        layout.addWidget(refresh_btn)

        add_btn = QPushButton("Add Expense")
        add_btn.clicked.connect(self.open_add_form)
        layout.addWidget(add_btn)

        monzo_btn = QPushButton("Sync with Monzo")
        monzo_btn.clicked.connect(self.sync_with_monzo)   # ✅ this works now
        layout.addWidget(monzo_btn)

        charts_btn = QPushButton("Show Charts")
        charts_btn.clicked.connect(self.open_charts)
        layout.addWidget(charts_btn)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        init_db()
        self.load_expenses()
        


    def load_expenses(self):
        self.expense_list.clear()
        for exp in get_expenses():
            # Schema: id, transaction_id, date, description, category, amount, currency, merchant
            self.expense_list.addItem(
                f"{exp[2]} | {exp[3]} | {exp[5]} {exp[6]} | {exp[7]}"
            )

    def open_add_form(self):
        form = AddExpenseForm(self)
        if form.exec():
            self.load_expenses()


    def open_charts(self):
        self.charts_window = ChartsWindow(budget=3)  # e.g., £1500 budget
        self.charts_window.show()

    def sync_with_monzo(self):
        client = MonzoClient(MONZO_ACCESS_TOKEN)
        accounts = client.get_accounts()

        if "accounts" not in accounts or not accounts["accounts"]:
            print("No accounts found:", accounts)
            return

        account_id = accounts["accounts"][0]["id"]
        transactions = client.get_transactions(account_id, limit=50)

        if "transactions" not in transactions:
            print("No transactions found:", transactions)
            return

        for tx in transactions["transactions"]:
            insert_transaction(tx)

        self.load_expenses()


