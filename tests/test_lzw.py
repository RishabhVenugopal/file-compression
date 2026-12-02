from algorithms.lzw import encode, decode
from util.bit_utils import pack_codes, unpack_codes
from util.metadata_utils import serialize_lzw_metadata, deserialize_lzw_metadata
import random


for i in range(100):
    data = bytes(random.choices(range(256), k=5000))

    encoded = encode(data)

    total_codes = len(encoded)

    packed = pack_codes(encoded)

    unpacked = unpack_codes(packed, total_codes)

    decoded = decode(unpacked)

    assert(decoded == data)

print("LZW passed!")

for i in range(100):
    data = bytes(random.choices(range(256), k=5000))

    encoded = encode(data)

    packed = pack_codes(encoded)

    metadata = serialize_lzw_metadata(len(encoded))

    total_codes = deserialize_lzw_metadata(metadata)

    unpacked = unpack_codes(packed, total_codes)

    decoded = decode(unpacked)

    assert(decoded == data)

print("LZW + serialization passed!")

