import struct
import random

MAGIC = b"COMP"

VERSION = 1

HUFFMAN = 1

LZW = 2


# General utils

def serialize_header(magic_num, version, algo_id, original_size):

    if magic_num != MAGIC:
        raise ValueError("Invalid magic bytes")

    if version != VERSION:
        raise ValueError("Unsupported version")

    if algo_id not in (HUFFMAN, LZW):
        raise ValueError("Unsupported algorithm")

    if type(original_size) is not int or not 0 <= original_size <= 2**64 - 1:
        raise ValueError("Invalid original size")
    
    return struct.pack(">4sBBQ", magic_num, version, algo_id, original_size)

def deserialize_header(metadata):
    if len(metadata) != 14:
        raise(ValueError("Header size must be 14 bytes"))
    
    magic_num, version, algo_id, original_size = struct.unpack(">4sBBQ", metadata)

    if magic_num != MAGIC:
        raise ValueError("Invalid file format")

    if version != VERSION:
        raise ValueError("Unsupported file version")

    if algo_id not in (HUFFMAN, LZW):
        raise ValueError("Unknown compression algorithm")

    return magic_num, version, algo_id, original_size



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

# LZW utils

def serialize_lzw_metadata(total_codes):
    if type(total_codes) is not int:
        raise(ValueError("Only int values permitted"))
    elif total_codes < 0 or total_codes > 2**64 - 1:
        raise(ValueError("Values must be between 2**64 - 1 and 0"))
    metadata = struct.pack(">Q", total_codes)
    return metadata

def deserialize_lzw_metadata(metadata):
    if len(metadata) != 8:
        raise(ValueError("LZW metadata must be exactly 8 bytes"))
    total_codes = struct.unpack(">Q", metadata)
    return total_codes[0]

