import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class SimilarityAnalyzer:
    def __init__(self):
        pass

    def comparate(self, embeddings_right_text, 
                  embeddings_left_text, right_boundary, left_boundary, max_value):
        
        #вычисление косинусного расстояния

        similarity_table = cosine_similarity(np.vstack(embeddings_right_text), 
                                             np.vstack(embeddings_left_text))
        
        similarity_table = np.clip(similarity_table, -1.0, 1.0)
        
        # обработка для случаев с максимальными значениями коэффициента

        if max_value == True: 
            for i in range(len(similarity_table)):
                max_v = max(similarity_table[i])
                k = [j if j==max_v else 0 for j in similarity_table[i]]
                similarity_table[i] = k

        # отсечение значений относительно установленных границ 

        finally_table = [[0] * similarity_table.shape[1] for _ in range(similarity_table.shape[0])]
        rows, cols = np.where((similarity_table >= right_boundary) & (similarity_table <= left_boundary))
        for i, j in zip(rows, cols):
            finally_table[i][j] = 1
        
        print(finally_table)
        return finally_table, similarity_table
        


