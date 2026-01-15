import streamlit as st
import pickle
import nltk 
from nltk.corpus import stopwords
import string
from nltk.stem.porter import PorterStemmer 
nltk.download('stopwords')

# creating a function to transform the messages 
def transform_text(text):

    # step 1: converting text into lowercase
    text = text.lower()

    # step 2: tokenization of text
    text = nltk.word_tokenize(text)
    
    # step 3: removing special character
    y=[]
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()
    
    # step 4: removing stopwords and punctuation
    for i in text:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()
    
    # step 5: stemming
    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)


ps = PorterStemmer()
tfidf = pickle.load(open(r"Model\vectorizer.pkl","rb"))
model = pickle.load(open(r"Model\model.pkl","rb"))

st.title("SMS Spam CLassifier")

input_sms = st.text_area("Enter the message")

# button
if st.button("Predict"):
    # 1. Preprocess
    transform_sms = transform_text(input_sms)

    # 2. Vectorize
    vector_input = tfidf.transform([transform_sms])

    # 3. Predict
    result = model.predict(vector_input)[0]

    # 4. Display
    if result == 1:
        st.header("Spam")
    else:
        st.header("Not Spam")








# Note :- to run it locally use " streamli run app.py " in terminal