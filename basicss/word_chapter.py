import spacy

with open ("C:/Users/Admin/Downloads/archive(1)/alice_in_wonderland.txt", "r") as f:
    text = f.read().replace("\n\n"," ").replace("\n"," ")
    chapters = text.split("CHAPTER ")[1:]
    print(chapters[0])

chapter1 = chapters[0]

nlp = spacy.load("en_core_web_sm")
doc = nlp(chapter1)

sentences = list(doc.sents)
print(sentences[1])