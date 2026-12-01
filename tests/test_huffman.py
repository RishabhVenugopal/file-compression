from algorithms.huffman import build_huffman_tree, generate_huffman_codes, encode, decode, build_frequency_table
from util.bit_utils import pack_bits, unpack_bits
from util.metadata_utils import serialize_frequencies, deserialize_frequencies

import random


for i in range(100):
    data = bytes(random.choices(range(256), k=5000))

    root = build_huffman_tree(build_frequency_table(data))

    table = {}
    generate_huffman_codes(root, "", table)

    encoded = encode(data, table)

    bits_length = len(encoded)

    packed = pack_bits(encoded)

    unpacked = unpack_bits(packed, bits_length)

    decoded = decode(root, unpacked)

    assert decoded == data

print("Huffman passed!")

for i in range(100):

    data = bytes(random.choices(range(256), k=5000))
    
    frequencies = build_frequency_table(data)

    root1 = build_huffman_tree(frequencies)

    serialized = serialize_frequencies(frequencies)


    deserialized = deserialize_frequencies(serialized)

    root2 = build_huffman_tree(deserialized)

    table1 = {}
    table2 = {}
    generate_huffman_codes(root1, "", table1)
    generate_huffman_codes(root2, "", table2)

    assert table1 == table2

print("Serializing Passed!")

for i in range(100):
    data = bytes(random.choices(range(256), k=5000))

    freq = build_frequency_table(data)

    root1 = build_huffman_tree(freq)

    table = {}
    generate_huffman_codes(root1, "", table)

    encoded = encode(data, table)

    bits_length = len(encoded)

    packed = pack_bits(encoded)

    serialized = serialize_frequencies(freq)

    unpacked = unpack_bits(packed, bits_length)

    deserialized = deserialize_frequencies(serialized)

    root2 = build_huffman_tree(deserialized)

    decoded = decode(root2, unpacked)

    assert decoded == data

print("Serializing + Huffman Passed!")