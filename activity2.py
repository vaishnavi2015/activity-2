def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    print('list of words which have same first and last character is /n:', lst)
    return ctr
words = ['abc', 'xyz', 'aba', '1221']
count = match_words(words)
print('the number of words which have same first and last character is:', count)