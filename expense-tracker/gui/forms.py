from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton
from db.database import insert_expense

class AddExpenseForm(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Expense")

        layout = QVBoxLayout()

        self.date_input = QLineEdit()
        self.date_input.setPlaceholderText("YYYY-MM-DD")
        layout.addWidget(QLabel("Date:"))
        layout.addWidget(self.date_input)

        self.merchant_input = QLineEdit()
        self.merchant_input.setPlaceholderText("Merchant")
        layout.addWidget(QLabel("Merchant:"))
        layout.addWidget(self.merchant_input)

        self.category_input = QLineEdit()
        self.category_input.setPlaceholderText("Category")
        layout.addWidget(QLabel("Category:"))
        layout.addWidget(self.category_input)

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Amount")
        layout.addWidget(QLabel("Amount:"))
        layout.addWidget(self.amount_input)

        self.currency_input = QLineEdit()
        self.currency_input.setPlaceholderText("Currency (e.g., GBP, USD)")
        layout.addWidget(QLabel("Currency:"))
        layout.addWidget(self.currency_input)

        save_btn = QPushButton("Save Expense")
        save_btn.clicked.connect(self.save_expense)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def save_expense(self):
        date = self.date_input.text()
        merchant = self.merchant_input.text()
        category = self.category_input.text()
        amount = float(self.amount_input.text())
        currency = self.currency_input.text()

        insert_expense(date, merchant, category, amount, currency)
        self.accept()
