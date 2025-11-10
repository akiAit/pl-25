class Client:
    def __init__(self, account_id, holder, balance, currency):
        self.id = account_id
        self.holder = holder
        self.balance = balance
        self.currency = currency

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def to_dict(self):
        return {
            "id": self.id,
            "holder": self.holder,
            "balance": self.balance,
            "currency": self.currency
        }


class Bank:
    def __init__(self):
        self.accounts = []

    def count_accounts(self):
        return len(self.accounts)

    def _find(self, account_id):
        for acc in self.accounts:
            if acc.id == account_id:
                return acc
        return None

    def _convert(self, amount, frm, to, rates):
        if frm == to:
            return amount
        pair = frm + "->" + to
        if pair in rates:
            return amount * rates[pair]
        if frm in rates:
            return amount * rates[frm]
        return None

    def total_balance(self, currency, rates):
        total = 0
        for acc in self.accounts:
            val = self._convert(acc.balance, acc.currency, currency, rates)
            if val is None:
                raise ValueError("Нет курса для " + acc.currency + " -> " + currency)
            total += val
        return total

    def find(self, account_id):
        acc = self._find(account_id)
        return acc.to_dict() if acc else None

    def search_holders(self, prefix):
        prefix = prefix.lower()
        result = []
        for acc in self.accounts:
            if acc.holder.lower().startswith(prefix):
                result.append(acc.to_dict())
        return result

    def deposit(self, account_id, amount):
        acc = self._find(account_id)
        if acc:
            return acc.deposit(amount)
        return False

    def withdraw(self, account_id, amount):
        acc = self._find(account_id)
        if acc:
            return acc.withdraw(amount)
        return False

    def transfer(self, from_id, to_id, amount):
        if amount <= 0:
            return False
        a = self._find(from_id)
        b = self._find(to_id)
        if not a or not b:
            return False
        if a.currency != b.currency:
            return False
        if a.balance < amount:
            return False
        a.balance -= amount
        b.balance += amount
        return True

    def transfer_fx(self, from_id, to_id, amount, rates):
        if amount <= 0:
            return False
        a = self._find(from_id)
        b = self._find(to_id)
        if not a or not b:
            return False
        converted = self._convert(amount, a.currency, b.currency, rates)
        if converted is None:
            return False
        if a.balance < amount:
            return False
        a.balance -= amount
        b.balance += converted
        return True

    def top_k_accounts(self, k):
        sorted_acc = sorted(self.accounts, key=lambda x: x.balance, reverse=True)
        return [acc.to_dict() for acc in sorted_acc[:k]]

    def lowest_balance(self):
        if not self.accounts:
            return None
        acc = min(self.accounts, key=lambda x: x.balance)
        return acc.to_dict()

    def avg_balance(self):
        sums = {}
        count = {}
        for acc in self.accounts:
            cur = acc.currency
            sums[cur] = sums.get(cur, 0) + acc.balance
            count[cur] = count.get(cur, 0) + 1
        return {c: sums[c] / count[c] for c in sums}

    def normalize_holders(self):
        changes = 0
        for acc in self.accounts:
            original = acc.holder
            norm = " ".join(original.split()).title()
            if norm != original:
                acc.holder = norm
                changes += 1
        return changes

    def set_currency(self, account_id, new_currency, rate):
        acc = self._find(account_id)
        if not acc:
            return False
        acc.balance *= rate
        acc.currency = new_currency
        return True

    def report(self):
        total = len(self.accounts)
        totals = {}
        for acc in self.accounts:
            totals[acc.currency] = totals.get(acc.currency, 0) + acc.balance
        avg = sum(totals.values()) / total if total > 0 else 0
        return {
            "total_accounts": total,
            "total_per_currency": totals,
            "avg_balance": avg
        }

    def remove_account(self, account_id):
        for i, acc in enumerate(self.accounts):
            if acc.id == account_id:
                del self.accounts[i]
                return True
        return False

    def add_account(self, account_id, holder, balance, currency):
        if self._find(account_id):
            return False
        self.accounts.append(Client(account_id, holder, balance, currency))
        return True

    def project_balance(self, account_id, months, monthly_rate):
        acc = self._find(account_id)
        if not acc:
            return None
        return acc.balance * ((1 + monthly_rate) ** months)

    def negative_balances(self):
        return [acc.to_dict() for acc in self.accounts if acc.balance < 0]

    def currency_distribution(self):
        dist = {}
        for acc in self.accounts:
            dist[acc.currency] = dist.get(acc.currency, 0) + 1
        return dist

    def average_balance(self):
        if not self.accounts:
            return 0
        return sum(acc.balance for acc in self.accounts) / len(self.accounts)