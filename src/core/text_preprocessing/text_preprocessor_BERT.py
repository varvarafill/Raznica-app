import re

class TextPreprocessorBERT:
    def __init__(self):    
        pass
#функция очистки текста от ненужных символов
    def clean_sentence(self, text):
        text = text.replace('“', "")
        text = text.replace('”', "")
        text = text.replace("\n", " ")
        text = text.replace('"', "")
        return text
    
    def separate_sentence(self, text):
        text = re.split(r'[.!?]\s*', text)
        text = [s.strip() for s in text if s.strip()]
        return text
    
    def clean_paragraph(self, text):
        text = text.replace('“', "")
        text = text.replace('”', "")
        text = text.replace('"', "")
        return text

    def separate_paragraph(self, text):
        text = text.split("\n")
        text = [s.strip() for s in text if s.strip()]
        return text
