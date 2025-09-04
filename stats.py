def get_num_words(text):
    words = text.split()
    return len(words)

def get_letters(text):
    letters = {}
    for char in text.lower():
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1
    return letters

def sort_dict(d):
    letter_list = []
    for key in d:
        letter_list.append({"name": key, "num": d[key]})
    letter_list.sort(key=sort_on, reverse=True)
    return letter_list

def sort_on(item):
    return item["num"]