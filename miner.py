from blockchain import Blockchain
from block import Block
from mempool import Mempool
from transactions import Transaction
import time

class Miner:
    def __init__(self, name):
        self.name = name

    def mine_block(self, blockchain, mempool):

        orig_datas = mempool.get_datas()
        
        if not orig_datas:
            print("немає data for Minencrafting")
            return None

        datas = list(orig_datas)


        last_block = blockchain.last_block
        index = last_block.index + 1
        timestamp = time.time()
        previous_hash = last_block.hash
        nonce = 0


        if len(datas) > 10:  
            sorted_datas = sorted(datas, key=lambda transaction: transaction['amount'] * 0.01, reverse=True)
            transactions_deserves_to_live= sorted_datas[:10]
            worse_transactions = sorted_datas[10:]
            for tx in worse_transactions:
                datas.remove(tx)
            datas = transactions_deserves_to_live

        new_block = Block(index, timestamp, datas, previous_hash, nonce)
        mempool.remove_data(datas)

        while not new_block.hash.startswith('0' * blockchain.difficulty):
            new_block.nonce += 1
            new_block.hash = new_block.calculate_hash()

        return new_block
    
    def add_block_to_chain(self, blockchain, block):
        if blockchain.add_block(block):
            print(f"Майнер {self.name} успішно дoдав блок №{block.index} до ланцюга")
        else:
            print(f"Майнер {self.name} не зміг додати блок №{block.index} до ланцюга")