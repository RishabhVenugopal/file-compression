import heapq

class Node:
    def __init__(self, byte, freq, count, left=None, right=None):
        self.char = byte
        self.freq = freq
        self.left = left
        self.right = right
        self.count = count


    def __lt__(self, other):
        if self.freq != other.freq:
            return self.freq < other.freq
        else:
            return self.count < other.count

def build_frequency_table(data):
    freq_table = [0] * 256
    for byte in data:
        freq_table[byte] += 1
    return freq_table


def build_huffman_tree(frequencies):

    if len(frequencies) != 256:
        raise(ValueError("Frequency table must contain all 256 possible byte values"))

    count = 0

    p_queue = []

    for byte, freq in enumerate(frequencies):
        if freq > 0:
            new_node = Node(byte, freq, count)
            count += 1
            heapq.heappush(p_queue, new_node)

    if not p_queue:
        return None

    while len(p_queue) > 1:
        nodeL = heapq.heappop(p_queue)
        nodeR = heapq.heappop(p_queue)
        new_node = Node(None, nodeL.freq + nodeR.freq, count, nodeL, nodeR)
        count += 1
        heapq.heappush(p_queue, new_node)
    return p_queue[0]

def generate_huffman_codes(root, code, table):
    if root is None:
        return
    if root.char != None:
        if code != "":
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
    if root is None:
        return b""
    if root.left is None and root.right is None:
        return bytes([root.char]) * len(bit_string)
    
    for c in bit_string:
        if c == '0':
            current = current.left
        else:
            current = current.right

        if current.left is None and current.right is None:
            decoded.append(current.char)
            current = root

    return bytes(decoded)

