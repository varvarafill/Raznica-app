class TextLoad:
    def __init__(self):
        pass

    def load(file_path):
        with open(file_path, 'r', encoding="utf-8") as f:
            texts = f.read()
            text = texts.replace('\ufeff', '')
        return text