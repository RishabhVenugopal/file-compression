# Huffman bit utils

def pack_bits(bit_string):
    if len(bit_string) % 8 != 0:
        bit_string = bit_string + "0" * (8 - len(bit_string) % 8)
    b = []

    for i in range(0, len(bit_string), 8):
        b.append(int(bit_string[i: i + 8], 2))

    return bytes(b)

def unpack_bits(data, bits_length):
    bit_string = "".join(f"{byte:08b}" for byte in data)
    return bit_string[0: bits_length]

# LZW bit utils

def pack_codes(codes: list[int]):
    buffer = 0
    packed = bytearray()
    width = 9
    bits_in_buffer = 0
    next_code = 256
    for n in codes:
        if next_code < 4096:
            next_code += 1
        buffer = buffer << width | n
        bits_in_buffer += width
        if next_code > (2 ** width) and width < 12:
            width += 1
        while bits_in_buffer >= 8:
            byte = buffer >> (bits_in_buffer - 8)
            packed.append(byte)
            bits_in_buffer -= 8
            buffer &= (1 << bits_in_buffer) - 1
    
    if bits_in_buffer != 0:
        packed.append(buffer << (8 - bits_in_buffer))
    return bytes(packed)

def unpack_codes(data: bytes, total_codes):
    unpacked = []
    width = 9
    next_code = 256
    buffer = 0
    bits_in_buffer = 0
    i = 0
    code = 0

    while len(unpacked) < total_codes:
        if next_code > 2**width and width < 12:
            width += 1
        while bits_in_buffer < width and i < len(data):
            buffer = (buffer << 8) | data[i]
            bits_in_buffer += 8
            i += 1
        code = buffer >> (bits_in_buffer - width)
        unpacked.append(code)
        bits_in_buffer -= width
        buffer = buffer & ((1 << bits_in_buffer) - 1)
        if next_code < 4096:
            next_code +=1
    return unpacked

        
        
        
        
        
        
        
            
            





