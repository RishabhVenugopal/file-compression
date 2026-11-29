def initialize_encoding_dictionary():
    dictionary = {}
    for i in range(256):
        dictionary[bytes([i])] = i
    return dictionary

def initialize_decoding_dictionary():
    dictionary = {}
    for i in range(256):
        dictionary[i] = bytes([i])
    return dictionary

def encode(data):
    dictionary = initialize_encoding_dictionary()
    encoded = []
    current = []
    next_code = 256
    i = 0
    while i < len(data):
        if bytes(current + [data[i]]) in dictionary:
            current.append(data[i])
            i += 1
        else:
            if next_code < 4096:
                dictionary[bytes(current + [data[i]])] = next_code
                next_code += 1
            encoded.append(dictionary[bytes(current)])
            current = []
    if current:
        encoded.append(dictionary[bytes(current)])
    return encoded

def decode(encoded):
    if not encoded:
        return b""
    dictionary = initialize_decoding_dictionary()
    previous = dictionary[encoded[0]]
    decoded = bytearray(previous)
    next_code = 256
    for i in range(1, len(encoded)):
        code = encoded[i]
        if code in dictionary:
            current = dictionary[code]
        elif code == next_code:
            current = previous + previous[:1]
        else:
            raise(ValueError("Invalid LZW code"))
        if next_code < 4096:
            dictionary[next_code] = previous + current[:1]
            next_code += 1
        decoded.extend(current)
        previous = current
    return bytes(decoded)







            
