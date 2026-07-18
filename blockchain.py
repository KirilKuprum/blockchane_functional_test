from block import Block
import time

class Blockchain:
    def __init__(self, difficulty=2):
        self.difficulty = difficulty
        self.chain = [self.create_genesis_block()]
    
    @property
    def last_block(self):
        if not self.chain:
            return None
        return self.chain[-1] 

    def create_genesis_block(self):
        return Block(index=0, timestamp=1700000000, previous_hash='0' * 64,data="Genesis Block",nonce=0)

    def add_block(self, block):
        if block.previous_hash != self.last_block.hash:
            print(f"Відхилено блок №{block.index} через ІНкоррект хеш минулого блоку")
            return False

        if block.hash != block.calculate_hash():
            print(f"Відхилено блок №{block.index} через ІНкоррект хеш")
            return False

        if not block.hash.startswith('0' * self.difficulty):
            print(f"Відхилено блок №{block.index} через невідповідність умові складності")
            return False

        self.chain.append(block)
        print(f'Блок №{block.index} дозволено ввійти до ланцюга')
        return True 

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current, previous = self.chain[i], self.chain[i - 1]

            if current.previous_hash != previous.hash:
                return False

            if current.hash != current.calculate_hash():
                return False
        return True

    def print_chain(self):
        for block in self.chain:
            print(block)