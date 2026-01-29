from hashids import Hashids
hashid = Hashids(salt='itci systems.', min_length=16)

def encoding_id(code):
    try:
        encode_id = hashid.encode(code)
        return encode_id
    except Exception as err:
        return None

def decoding_id(code):
    try:
        decode_id = hashid.decode(code)[0]
        return decode_id
    except Exception as err:
        return None