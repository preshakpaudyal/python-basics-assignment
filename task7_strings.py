sentence = input("Enter a Sentence : ").replace(".","")
temp_sentence = sentence.strip().replace(" ","")
alphabets_length = len(temp_sentence)
space_length = len(sentence)-len(temp_sentence)
vowel = 0 
consunant = 0
v = ["a","e","i","o","u"]
for i in sentence.lower():
    if i in v:
        vowel +=1
    elif i.isdigit() == False:
        consunant +=1
print(f" Vowels = {vowel} \n Consunant = {consunant} \n Length = {alphabets_length} \n Total Spaces = {space_length}")

# 1. String processing is critical in cybersecurity and NLP because most data (passwords, commands, text, messages) is in string form, and analyzing or manipulating strings correctly is essential for security checks, pattern recognition, and natural language understanding.
# 2. Improper string handling can introduce vulnerabilities like injection attacks, buffer overflows, data leaks, or incorrect parsing, which can be exploited by attackers or cause system errors.
