def clean(text: str) -> str:
    return text.strip()

def lower(text: str) -> str:
    return text.lower()

def no_punct(text: str) -> str:
    return text.replace("!", "").replace(".", "").replace(",", "")

def reverse(text: str) -> str:
    return text[::-1]

def capitalize_first(text: str) -> str:
    return text.capitalize()

def run_pipeline(data: str, pipeline: list) -> str:
    result = data
    for step in pipeline:
        result = step(result)
    return result

if __name__ == "__main__":
    pipeline = [clean, lower, no_punct, reverse, capitalize_first]
    print(run_pipeline("  HELLO!  ", pipeline))