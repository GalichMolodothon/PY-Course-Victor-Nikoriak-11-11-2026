def get_logs():
    yield "INFO: Server started"
    yield "ERROR: Disk full"
    yield "WARNING: High latency"
    yield "ERROR: DB timeout"

def filter_errors(stream):
    for error in stream:
        if "ERROR" in error:
            yield error

def extract_message(stream):
    for error in stream:
        yield error.replace("ERROR: ", "")

print(list(extract_message(filter_errors(get_logs()))))
for error_message in extract_message(filter_errors(get_logs())):
    print(error_message)