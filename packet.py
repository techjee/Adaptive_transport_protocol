import json

def create_packet(seq, data):
    return json.dumps({
        "seq": seq,
        "data": data
    }).encode()

def create_ack(seq):
    return json.dumps({
        "ack": seq
    }).encode()

def parse_message(msg_bytes):
    return json.loads(msg_bytes.decode())