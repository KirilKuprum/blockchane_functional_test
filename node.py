import block
from blockchain import Blockchain
from block import Block
from mempool import Mempool

class Node:
    def __init__(self, node_id, blockchain, my_address):
        self.id = node_id
        self.blockchain = blockchain
        self.my_address = my_address 
        self.trusted_addresses = []

    def add_friend_address(self, f_a):
        self.trusted_addresses.append(f_a)

    def get_nodes_by_adresses(self, incoming_addresses):
        for address in incoming_addresses:
            if address != self.my_address and address not in self.trusted_addresses:
                self.trusted_addresses.append(address)
                print(f"Вузол {self.id} зберіг нову довірену адресу: {address}")


    def get_blockchain(self, other, mempool=None):
        if other.blockchain.is_chain_valid() and len(other.blockchain.chain) > len(self.blockchain.chain):

            if mempool is not None:
                other_chain_data = [] 
                for block in other.blockchain.chain:
                    if block.index != 0:
                        other_chain_data.append(block.data)
                
                for my_block in self.blockchain.chain:
                    if my_block.index == 0:
                        continue 
                    
                    if my_block.data not in other_chain_data:
                        mempool.add_data(my_block.data)
                        print(f"[ЗАХИСТ] Дані меншого блоку №{my_block.index} '{my_block.data}' успішно перенесено в мемпул!")

            self.blockchain = other.blockchain
            return self.blockchain
            
        return self.blockchain
    
    def add_block_in_blockchain(self, block):
        if self.blockchain.add_block(block):
            print(f"Вузол {self.id} успішно дodав блок №{block.index} до ланцюга")
        else:
            print(f"Вузол {self.id} не зміг дodати блок №{block.index} до ланцюга")
