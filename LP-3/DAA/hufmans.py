class Node:
    def __init__(self, freq, symbol, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right
        self.huff = ''   # will store 0/1


def printNodes(node, val=''):
    newVal = val + str(node.huff)

    # left
    if node.left:
        printNodes(node.left, newVal)

    # right
    if node.right:
        printNodes(node.right, newVal)

    # leaf → print the code
    if not node.left and not node.right:
        print(f"{node.symbol} -> {newVal}")


# Characters
chars = ['a', 'b', 'c', 'd', 'e', 'f', 'g']

# Frequencies
freq = [4, 7, 12, 14, 17, 43, 54]

# Create list of nodes
nodes = []
for i in range(len(chars)):
    nodes.append(Node(freq[i], chars[i]))

# Construct Huffman Tree
while len(nodes) > 1:

    # sort by frequency (ascending)
    nodes = sorted(nodes, key=lambda x: x.freq)

    # pick two smallest nodes
    left = nodes[0]
    right = nodes[1]

    # assign binary values
    left.huff = '0'
    right.huff = '1'

    # create new internal node
    newNode = Node(
        left.freq + right.freq,
        left.symbol + right.symbol,
        left,
        right
    )

    # remove used nodes
    nodes.remove(left)
    nodes.remove(right)

    # add new parent node
    nodes.append(newNode)

# Final Huffman Codes
printNodes(nodes[0])
