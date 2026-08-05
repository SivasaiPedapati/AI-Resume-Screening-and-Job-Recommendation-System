import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle


data = pd.read_csv("job_data.csv")


vectorizer = TfidfVectorizer()


job_vectors = vectorizer.fit_transform(data["Skills"])


model = {
    "vectorizer": vectorizer,
    "job_vectors": job_vectors,
    "jobs": data
}


with open("model.pkl","wb") as file:
    pickle.dump(model,file)


print("Model trained successfully")