from sentence_transformers import SentenceTransformer
import json

class TextVectorizerBERT():
    def __init__(self):
        self.deep_vk = SentenceTransformer("deepvk/USER-base")
        self.sbert_ai_forever = SentenceTransformer("ai-forever/sbert_large_nlu_ru")
    
    # сохранение векторов в файл формата json
    def save_results(self, output_file, query_embeddings):
        with open(output_file, 'w') as f:
            json.dump(query_embeddings, f)
        
    #векторизация с помощью модели Deep_VK
    def vectorize_deep_vk(self, text, output_file):
        query_embeddings = self.deep_vk.encode(text, normalize_embeddings=True)
        query_embeddings = query_embeddings.tolist()
        self.save_results(output_file, query_embeddings)
        return query_embeddings
    
    # векторизация с помощью SBERT
    def vectorize_sbert(self, text, output_file):
        query_embeddings = self.sbert_ai_forever.encode(text, normalize_embeddings=True)
        query_embeddings = query_embeddings.tolist()
        self.save_results(output_file, query_embeddings)
        return query_embeddings
    