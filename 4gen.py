from gensim.downloader import load
import torch
from transformers import pipeline

model=load("glove-wiki-gigaword-50")
torch.manual_seed(42)

def enrich(prompt):
    ep=" "
    words=prompt.split()
    for word in words:
        sw=model.most_similar(words,topn=3)
        enw=[]
        for s,w in sw:
            enw.append(enw)
        ep+=" "," ".join(enw)
    return ep

op="lung cancer"
ep=enrich(op)

print("original prompt:",op)
print("enriched prompt:",ep)

generator=pipeline("text_generation",model="gpt2",tokenizer="gpt2")
response=generator(op,max_length=200,num_return_sequence=1,no_repeat_ngram_size=2,top_p=0.95,temperature=0.7)
print("Prompt reesponse\n",response[0]["generated_text"])
response=generator(ep,max_length=200,num_return_sequence=1,no_repeat_ngram_size=2,top_p=0.95,temperature=0.7)
print("Enriched Prompt reesponse\n",response[0]["generated_text"])


        