from algorithms.huffman import build_huffman_tree, generate_huffman_codes, encode, decode
from algorithms.bit_utils import pack_bits, unpack_bits
import random


for i in range(100):
    data = bytes(random.choices(range(256), k=5000))

    root = build_huffman_tree(data)

    table = {}
    generate_huffman_codes(root, "", table)

    encoded = encode(data, table)

    bits_length = len(encoded)

    packed = pack_bits(encoded)

    unpacked = unpack_bits(packed, bits_length)

    decoded = decode(root, unpacked)

    assert decoded == data

print("Huffman passed!")