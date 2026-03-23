import zlib, base64


def compress(inputfile, outputfile):
    data = open(inputfile,'r').read()
    data_byte = bytes(data, 'utf-8')
    compressed_data = base64.b64encode(zlib.compress(data_byte,9)) 
    decoded_data = compressed_data.decode('utf-8')
    compressed_file = open(outputfile,'w').write(decoded_data)


def decompress(inputfile, outfile):
    file_content = open(inputfile, 'r').read()
    encoded_data = file_content.encode('utf-8')
    decompressed_data = zlib.decompress(base64.b64decode(encoded_data))
    decoded_data = decompressed_data.decode('utf-8')
    decompressed_file = open(outfile,'w').write(decoded_data)

decompress('compressed.txt','decompressed.txt')