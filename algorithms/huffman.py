import heapq

class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(data):

    if (not data):
        return None
    
    distinct_chars = dict.fromkeys(data, 0)

    for c in data:
        distinct_chars[c] += 1

    p_queue = []

    for c in distinct_chars:
        new_node = Node(c, distinct_chars[c])
        heapq.heappush(p_queue, new_node)

    while (len(p_queue) > 1):
        nodeL = heapq.heappop(p_queue)
        nodeR = heapq.heappop(p_queue)
        new_node = Node(None, nodeL.freq + nodeR.freq, nodeL, nodeR)
        heapq.heappush(p_queue, new_node)
    return p_queue[0]

def generate_huffman_codes(root, code, table):
    if (root is None):
        return
    if (root.char != None):
        if (code != ""):
            table[root.char] = code
        else:
            table[root.char] = "0"
    generate_huffman_codes(root.left, code + '0', table)
    generate_huffman_codes(root.right, code + '1', table)


def encode(data, table):
    encoded = []
    for c in data:
        encoded.append(table[c])
    return "".join(encoded)

def decode(root, bit_string):
    decoded = []
    current = root
    if (root is None):
        return b""
    if (root.left is None and root.right is None):
        return bytes([root.char]) * len(bit_string)
    
    for c in bit_string:
        if (c == '0'):
            current = current.left
        else:
            current = current.right

        if (current.left is None and current.right is None):
            decoded.append(current.char)
            current = root

    return bytes(decoded)

