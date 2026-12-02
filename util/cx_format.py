from metadata_utils import deserialize_header

HUFFMAN = 1
LZW = 2

def write_cx_file(file_name, header, algorithm_metadata, payload):
    data = header + algorithm_metadata + payload

    with open(file_name + ".cx", "wb") as file:
        file.write(data)

    return file

def read_cx_file(file_name):

    with open(file_name, "rb") as file:
        data = file.read()

    if (len(data) < 14):
        raise ValueError("File is too small to contain a header")
    header = data[:14]

    results = deserialize_header(header)

    if results[2] == HUFFMAN:
        algorithm_metadata = data[14:1038]
        if len(algorithm_metadata) != 1024:
            raise ValueError("Incomplete Huffman metadata")
        payload = data[1038:]
    elif results[2] == LZW:
        algorithm_metadata = data[14:22]
        if len(algorithm_metadata) != 8:
            raise ValueError("Incomplete LZW metadata")
        payload = data[22:]

    return header, algorithm_metadata, payload
