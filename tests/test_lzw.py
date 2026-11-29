from algorithms.lzw import encode, decode
from algorithms.bit_utils import pack_codes, unpack_codes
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