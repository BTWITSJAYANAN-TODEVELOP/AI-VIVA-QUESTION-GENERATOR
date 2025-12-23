from sklearn.feature_extraction.text import TfidfVectorizer

def extract_keywords(tokens, top_n=10):
    text = " ".join(tokens)
    vectorizer = TfidfVectorizer(max_features=top_n)
    vectorizer.fit([text])
    return vectorizer.get_feature_names_out()
