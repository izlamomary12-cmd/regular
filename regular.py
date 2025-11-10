import re
text = 'The following example creates an arraylist with a capacity of 5o elements. four elements are there'
words = re.findall(r'\b[aAeE]\w*',text)
print('words srarting with "a" or "e"')
print(words)