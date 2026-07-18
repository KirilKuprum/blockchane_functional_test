import random
import threading
from blockchain import Blockchain
from node import Node
from miner import Miner
from mempool import Mempool
from block import Block
from transactions import Transaction
import time

def generate_random_transactions(mempool):
    users = ["Alice", "Bob", "Charlie", "Dave", "Eve", "Ivan", "Kiril", "Anna"]
    
    while True:
        vidpravnik = random.choice(users)
        otrymuwach = random.choice([user for user in users if user != vidpravnik])
        amount = random.randint(1, 1000)
        
        transaction = Transaction(vidpavnik=vidpravnik, otrymuwach=otrymuwach, amount=amount)
        mempool.add_data(transaction)

        time.sleep(0.3)

def main():
    shared_mempool = Mempool()
    
    node1 = Node(1, Blockchain(), "addr1")
    node2 = Node(2, Blockchain(), "addr2")
    
    node1.add_friend_address("addr2")
    node2.add_friend_address("addr1")
    
    miner = Miner("hanakompu")
    
    generator_thread = threading.Thread(
        target=generate_random_transactions, 
        args=(shared_mempool,), 
        daemon=True
    )
    generator_thread.start()
    
    time.sleep(2)

    new_block = miner.mine_block(node1.blockchain, shared_mempool)
    print(new_block)
    if new_block:
        node1.add_block_in_blockchain(new_block)

    time.sleep(2)
    
    new_block2 = miner.mine_block(node2.blockchain, shared_mempool)
    if new_block2:
        node2.add_block_in_blockchain(new_block2)

    time.sleep(2)

    new_block3 = miner.mine_block(node2.blockchain, shared_mempool)
    if new_block3:
        node2.add_block_in_blockchain(new_block3)

    print(f"\nперед синхронізацією:")
    print(f"Node1 довжина: {len(node1.blockchain.chain)}")
    print(f"Node2 довжина: {len(node2.blockchain.chain)}")
    
    print("\nпісля синхронізації:")
    node1.blockchain = node1.get_blockchain(node2, shared_mempool)
    print(f"Node1 довжина: {len(node1.blockchain.chain)}\n")

if __name__ == "__main__":
    main()