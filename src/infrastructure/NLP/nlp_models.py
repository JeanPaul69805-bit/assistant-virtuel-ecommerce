import nltk
import string
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Télécharger ressources nltk
nltk.download('stopwords')

# Données d'entraînement (exemple)
data = [
    ("bonjour", "salutation"),
    ("salut", "salutation"),
    ("je veux acheter un téléphone", "achat"),
    ("montre moi des chaussures", "achat"),
    ("quel est le prix de ce produit", "info"),
    ("donne moi les details", "info")
]

texts = [x[0] for x in data]
labels = [x[1] for x in data]

# Nettoyage du texte
def preprocess(text):
    text = text.lower()
    text = "".join([c for c in text if c not in string.punctuation])
    words = text.split()
    words = [w for w in words if w not in stopwords.words("french")]
    return " ".join(words)

texts_clean = [preprocess(t) for t in texts]

# Vectorisation
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts_clean)

# Modèle
model = LogisticRegression()
model.fit(X, labels)

# Test
def predict(sentence):
    sentence = preprocess(sentence)
    vec = vectorizer.transform([sentence])
    return model.predict(vec)[0]

# Exemple
print(predict("je cherche un ordinateur"))

