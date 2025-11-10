import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                              QPushButton, QLabel, QLineEdit, 
                             QTextEdit, QDialog, QMessageBox, QInputDialog)


from bank1 import Bank


# Базовый класс для диалоговых окон
class BankDialog(QDialog):
    def __init__(self, bank, parent=None):
        super().__init__(parent)
        self.bank = bank
        self.setWindowTitle("Bank Operation")
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

    def add_widgets(self, widgets):
        for widget in widgets:
            self.layout.addWidget(widget)


# Окно для добавления счета
class AddAccountDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Add Account")
        
        self.id_input = QLineEdit()
        self.holder_input = QLineEdit()
        self.balance_input = QLineEdit()
        self.currency_input = QLineEdit()
        self.submit_btn = QPushButton("Add Account")
        self.result_label = QLabel()
        
        self.submit_btn.clicked.connect(self.add_account)
        
        widgets = [
            QLabel("Account ID:"), self.id_input,
            QLabel("Holder:"), self.holder_input,
            QLabel("Balance:"), self.balance_input,
            QLabel("Currency:"), self.currency_input,
            self.submit_btn, self.result_label
        ]
        self.add_widgets(widgets)

    def add_account(self):
        try:
            account_id = self.id_input.text()
            holder = self.holder_input.text()
            balance = float(self.balance_input.text())
            currency = self.currency_input.text()
            
            if self.bank.add_account(account_id, holder, balance, currency):
                self.result_label.setText("Account added successfully!")
            else:
                self.result_label.setText("Account ID already exists!")
        except ValueError:
            self.result_label.setText("Invalid input!")


# Окно для поиска счета
class FindAccountDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Find Account")
        
        self.id_input = QLineEdit()
        self.search_btn = QPushButton("Search")
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        
        self.search_btn.clicked.connect(self.search_account)
        
        widgets = [
            QLabel("Account ID:"), self.id_input,
            self.search_btn, QLabel("Result:"), self.result_text
        ]
        self.add_widgets(widgets)

    def search_account(self):
        account_id = self.id_input.text()
        result = self.bank.find(account_id)
        if result:
            self.result_text.setText(str(result))
        else:
            self.result_text.setText("Account not found!")


# Окно для депозита
class DepositDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Deposit")
        
        self.id_input = QLineEdit()
        self.amount_input = QLineEdit()
        self.deposit_btn = QPushButton("Deposit")
        self.result_label = QLabel()
        
        self.deposit_btn.clicked.connect(self.deposit)
        
        widgets = [
            QLabel("Account ID:"), self.id_input,
            QLabel("Amount:"), self.amount_input,
            self.deposit_btn, self.result_label
        ]
        self.add_widgets(widgets)

    def deposit(self):
        try:
            account_id = self.id_input.text()
            amount = float(self.amount_input.text())
            
            if self.bank.deposit(account_id, amount):
                self.result_label.setText("Deposit successful!")
            else:
                self.result_label.setText("Deposit failed!")
        except ValueError:
            self.result_label.setText("Invalid amount!")


# Окно для снятия средств
class WithdrawDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Withdraw")
        
        self.id_input = QLineEdit()
        self.amount_input = QLineEdit()
        self.withdraw_btn = QPushButton("Withdraw")
        self.result_label = QLabel()
        
        self.withdraw_btn.clicked.connect(self.withdraw)
        
        widgets = [
            QLabel("Account ID:"), self.id_input,
            QLabel("Amount:"), self.amount_input,
            self.withdraw_btn, self.result_label
        ]
        self.add_widgets(widgets)

    def withdraw(self):
        try:
            account_id = self.id_input.text()
            amount = float(self.amount_input.text())
            
            if self.bank.withdraw(account_id, amount):
                self.result_label.setText("Withdrawal successful!")
            else:
                self.result_label.setText("Withdrawal failed!")
        except ValueError:
            self.result_label.setText("Invalid amount!")


# Окно для перевода
class TransferDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Transfer")
        
        self.from_input = QLineEdit()
        self.to_input = QLineEdit()
        self.amount_input = QLineEdit()
        self.transfer_btn = QPushButton("Transfer")
        self.result_label = QLabel()
        
        self.transfer_btn.clicked.connect(self.transfer)
        
        widgets = [
            QLabel("From Account ID:"), self.from_input,
            QLabel("To Account ID:"), self.to_input,
            QLabel("Amount:"), self.amount_input,
            self.transfer_btn, self.result_label
        ]
        self.add_widgets(widgets)

    def transfer(self):
        try:
            from_id = self.from_input.text()
            to_id = self.to_input.text()
            amount = float(self.amount_input.text())
            
            if self.bank.transfer(from_id, to_id, amount):
                self.result_label.setText("Transfer successful!")
            else:
                self.result_label.setText("Transfer failed!")
        except ValueError:
            self.result_label.setText("Invalid amount!")


# Окно для отчета
class ReportDialog(BankDialog):
    def __init__(self, bank, parent=None):
        super().__init__(bank, parent)
        self.setWindowTitle("Bank Report")
        
        self.report_btn = QPushButton("Generate Report")
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        
        self.report_btn.clicked.connect(self.generate_report)
        
        widgets = [self.report_btn, self.result_text]
        self.add_widgets(widgets)

    def generate_report(self):
        report = self.bank.report()
        self.result_text.setText(str(report))


# Главное окно
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.bank = Bank()
        self.init_ui()
        
        # Добавим тестовые данные
        self.bank.add_account("1", "John Doe", 1000.0, "USD")
        self.bank.add_account("2", "Jane Smith", 2000.0, "EUR")
        self.bank.add_account("3", "Bob Johnson", 1500.0, "USD")

    def init_ui(self):
        self.setWindowTitle("Bank Management System")
        self.setGeometry(100, 100, 400, 500)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Создаем кнопки для различных операций
        buttons = [
            ("Add Account", self.open_add_account),
            ("Find Account", self.open_find_account),
            ("Deposit", self.open_deposit),
            ("Withdraw", self.open_withdraw),
            ("Transfer", self.open_transfer),
            ("Bank Report", self.open_report),
            ("Count Accounts", self.show_count),
            ("Top-K Accounts", self.open_top_k),
            ("Negative Balances", self.show_negative_balances),
            ("Currency Distribution", self.show_currency_distribution)
        ]
        
        for text, slot in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(slot)
            layout.addWidget(btn)
        
        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)

    def open_add_account(self):
        dialog = AddAccountDialog(self.bank, self)
        dialog.exec()

    def open_find_account(self):
        dialog = FindAccountDialog(self.bank, self)
        dialog.exec()

    def open_deposit(self):
        dialog = DepositDialog(self.bank, self)
        dialog.exec()

    def open_withdraw(self):
        dialog = WithdrawDialog(self.bank, self)
        dialog.exec()

    def open_transfer(self):
        dialog = TransferDialog(self.bank, self)
        dialog.exec()

    def open_report(self):
        dialog = ReportDialog(self.bank, self)
        dialog.exec()

    def show_count(self):
        count = self.bank.count_accounts()
        QMessageBox.information(self, "Account Count", f"Total accounts: {count}")

    def open_top_k(self):
        k, ok = QInputDialog.getInt(self, "Top-K Accounts", "Enter K:", 3, 1, 10, 1)
        if ok:
            top_k = self.bank.top_k_accounts(k)
            dialog = BankDialog(self.bank, self)
            dialog.setWindowTitle(f"Top-{k} Accounts")
            text_edit = QTextEdit()
            text_edit.setPlainText(str(top_k))
            dialog.layout.addWidget(text_edit)
            dialog.exec()

    def show_negative_balances(self):
        negative = self.bank.negative_balances()
        dialog = BankDialog(self.bank, self)
        dialog.setWindowTitle("Negative Balances")
        text_edit = QTextEdit()
        text_edit.setPlainText(str(negative))
        dialog.layout.addWidget(text_edit)
        dialog.exec()

    def show_currency_distribution(self):
        dist = self.bank.currency_distribution()
        dialog = BankDialog(self.bank, self)
        dialog.setWindowTitle("Currency Distribution")
        text_edit = QTextEdit()
        text_edit.setPlainText(str(dist))
        dialog.layout.addWidget(text_edit)
        dialog.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())