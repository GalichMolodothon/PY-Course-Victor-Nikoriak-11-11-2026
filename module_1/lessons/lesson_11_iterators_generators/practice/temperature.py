raw = [None, 98.6, 37.0, None, 101.3, 36.6, 212.0, None, 40.1]

def clean_nulls(stream):
    for data in stream:
        if data is not None:
            yield data

def to_celsius(stream):
    for data in stream:
        if data > 50:
            yield (data - 32) * 5 / 9
        else:
            yield data

def batch(stream, size):
    chunk = []
    for data in stream:
        chunk.append(data)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk: yield chunk

print(list(batch(to_celsius(clean_nulls(raw)), 3)))
print(list(batch(to_celsius(clean_nulls(raw)), 4)))
print(list(batch(to_celsius(clean_nulls([])), 4)))