from gensim.downloader import load
import random
print("Loading pretrained GloVe model(50-dimensions)...")
model=load("glove-wiki-gigaword-50")
print("Model loaded successfully")

def create_paragraph(iw,sws):
    paragraph=f"The topic of{iw} is facinating,often linked with terms like"
    random.shuffle(sws)
    for word in sws:
        paragraph+=str(word)+","
    paragraph=paragraph.rstrip(",")+"."
    return paragraph

iw="hacking"
sws=model.most_similar(iw,topn=5)
words=[word for word,s in sws]
paragraph= create_paragraph(iw,words)
print(paragraph)