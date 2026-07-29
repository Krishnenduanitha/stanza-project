import stanza

# Download the Hindi model (only needed the first time)
stanza.download('hi')

# Create a Hindi pipeline
nlp = stanza.Pipeline('hi')

# Hindi sentence
text = "राम स्कूल जाता है।"

# Process the sentence
doc = nlp(text)

# Print token information
for sentence in doc.sentences:
    for word in sentence.words:
        print(f"Text: {word.text}")
        print(f"Lemma: {word.lemma}")
        print(f"UPOS: {word.upos}")
        print(f"XPOS: {word.xpos}")
        print(f"Head: {word.head}")
        print(f"DepRel: {word.deprel}")
        print("-" * 30)