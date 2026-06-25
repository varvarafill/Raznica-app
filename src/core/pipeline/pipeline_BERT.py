from core.text_preprocessing.text_preprocessor_BERT import TextPreprocessorBERT
from core.text_vectorizing.vectorizer_BERT import TextVectorizerBERT
from core.comparison.similarity import SimilarityAnalyzer

class ComparisonPipelineBERT:
    def __init__(self):
        self.preprocessor = TextPreprocessorBERT()
        self.vectorizer = TextVectorizerBERT()
        self.similarity = SimilarityAnalyzer()


    def compare_sentence(self, right_text, left_text, 
                      right_boundary, left_boundary, max, model_type):
        
        # предобработка
        right_text = self.preprocessor.separate_sentence(self.preprocessor.clean_sentence(right_text))
        left_text = self.preprocessor.separate_sentence(self.preprocessor.clean_sentence(left_text))

        # векторизация
        if model_type == "sbert":
            embeddings_right_text = self.vectorizer.vectorize_sbert(right_text, 
                                                                    "src\output\BERT\SBERT\output_right.json")
            embeddings_left_text = self.vectorizer.vectorize_sbert(left_text, 
                                                                    "src\output\BERT\SBERT\output_left.json")
        else:
            embeddings_right_text = self.vectorizer.vectorize_deep_vk(right_text, 
                                                                    "src\output\BERT\DEEP_VK\output_right.json")
            embeddings_left_text = self.vectorizer.vectorize_deep_vk(left_text, 
                                                                    "src\output\BERT\DEEP_VK\output_left.json")
            
        # сравнение 
        similarity_matrix = self.similarity.comparate(embeddings_right_text, embeddings_left_text,
                                                      right_boundary, left_boundary, max)
        return similarity_matrix            

    def compare_paragraph(self, right_text, left_text, 
                      right_boundary, left_boundary, max, model_type):
        
        # предобработка
        right_text = self.preprocessor.separate_paragraph(self.preprocessor.clean_paragraph(right_text))
        left_text = self.preprocessor.separate_paragraph(self.preprocessor.clean_paragraph(left_text))

        # векторизация
        if model_type == "sbert":
            embeddings_right_text = self.vectorizer.vectorize_sbert(right_text, 
                                                                    "src\output\BERT\SBERT\output_right.json")
            embeddings_left_text = self.vectorizer.vectorize_sbert(left_text, 
                                                                    "src\output\BERT\SBERT\output_left.json")
        else:
            embeddings_right_text = self.vectorizer.vectorize_deep_vk(right_text, 
                                                                    "src\output\BERT\DEEP_VK\output_right.json")
            embeddings_left_text = self.vectorizer.vectorize_deep_vk(left_text, 
                                                                    "src\output\BERT\DEEP_VK\output_left.json")
            
        # сравнение 
        similarity_matrix = self.similarity.comparate(embeddings_right_text, embeddings_left_text,
                                                      right_boundary, left_boundary, max)
        return similarity_matrix   


