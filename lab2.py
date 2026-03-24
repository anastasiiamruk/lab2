from dataclasses import dataclass

@dataclass(frozen=True)
class Vote:
    blockId: str

@dataclass
class Block:
    blockId: str
    view: int


votes = set()
blocks_by_view = {}
chain = []
current_view = 0


def try_add_to_chain():
    global current_view

    while True:
        block = blocks_by_view.get(current_view)

        if (
            block is not None and
            Vote(block.blockId) in votes
        ):
            chain.append(block)
            current_view += 1
        else:
            break

with open('lab2.csv') as data:
    for line in data:
        recordType, blockId, vote, view = [s.strip() for s in line.split(',')]

        if recordType == 'block':
            new_block = Block(blockId, int(view))
            blocks_by_view[new_block.view] = new_block

        elif recordType == 'vote':
            new_vote = Vote(blockId) 
            votes.add(new_vote)

        else:
            continue

        try_add_to_chain()


print("Final chain:")
for block in chain:
    print(block)