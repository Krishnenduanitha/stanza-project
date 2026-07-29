import stanza

# Load Hindi pipeline
nlp = stanza.Pipeline(
    lang='hi',
    processors='tokenize,pos,lemma,depparse'
)

text = "राम स्कूल जाता है।"

doc = nlp(text)

sentence_no = 1

print(f"<Sentence id=\"{sentence_no}\">")

chunk_no = 1

for sent in doc.sentences:

    for word in sent.words:

        # Very simple chunk guess
        if word.upos in ["NOUN", "PROPN", "PRON"]:
            chunk = "NP"

        elif word.upos in ["VERB", "AUX"]:
            chunk = "VGF"

        elif word.upos == "ADJ":
            chunk = "JJP"

        elif word.upos == "ADP":
            chunk = "PSP"

        else:
            chunk = "NULL"

        print(f"{chunk_no}\t((\t{chunk}")
        print(f"{chunk_no}.1\t{word.text}\t{word.xpos}")
        print("\t))")

        chunk_no += 1

print("</Sentence>")