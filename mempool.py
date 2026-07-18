from transactions import Transaction

class Mempool:
    def __init__(self):
        self.datas = []

    def add_data(self, transaction):
        transaction = transaction.to_dict() if isinstance(transaction, Transaction) else transaction
        self.datas.append(transaction)

    def remove_data(self, transactions):
        for tx in transactions:
            if tx in self.datas:
                self.datas.remove(tx)

    def get_datas(self):
        return self.datas