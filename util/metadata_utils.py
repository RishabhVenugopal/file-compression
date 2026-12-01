import struct
import random


# Huffman utils

def serialize_frequencies(frequencies):
    if (len(frequencies) != 256):
        raise(ValueError("Frequency table must contain exactly 256 frequencies"))

    for n in frequencies:
        if not (type(n) is int and n <= 2**32 - 1 and n >= 0):
            raise(ValueError("Invalid frequency table"))
    metadata = struct.pack(">256I", *frequencies)
    return metadata

def deserialize_frequencies(metadata):
    frequencies = struct.unpack(">256I", metadata)
    return list(frequencies)
