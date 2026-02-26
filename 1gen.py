from gensim.downloader import load
print("Loading pretrained GloVe model(50-dimensions)...")
model=load("glove-wiki-gigaword-50")
def ewr():
    result=model.most_similar(positive=['king','women'],negative=['man'],topn=1)
    print("\n king-man+women=?",result[0][0])
    print("Similarity",result[0][1])
    result=model.most_similar(positive=['paris','italy'],negative=['france'],topn=1)
    print("\n paris-france+italy=?",result[0][0])
    print("Similarity",result[0][1])
    result=model.most_similar(positive=['programming'],topn=5)
    print("\n Top 5 words similar to 'programming':")
    for word,similarity in result:
     print(word,similarity)
ewr()