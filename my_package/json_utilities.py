import json

def load_file(text):
    try:
        with open(f"{text}","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return 
    except json.JSONDecodeError:
        return None

def save_file(text,stuff):
    try:
        with open(f"{text}","w") as file:
            json.dump(stuff,file)
    except FileNotFoundError:
        return None
