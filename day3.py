def second_largest(numbers):
    if not numbers:
        return None
    max=numbers[0]
    sec_max=None
    for i in range(len(numbers)):
        if numbers[i]>max:
            sec_max=max
            max=numbers[i]
        elif numbers[i]<max and (sec_max==None or numbers[i]>sec_max):
            sec_max=numbers[i]
    return sec_max

print(second_largest([4, 1, 7, 7, 3]))

def remove_duplicates(items):
    seen=set()
    new_list=[]
    for item in items:
        if item not in seen:
            seen.add(item)
            new_list.append(item)
    return new_list

print(remove_duplicates(["a", "b", "a", "c", "b"]))

def word_count(text):
    text=text.lower()
    l=text.split()
    count=dict()
    for word in l:
        word=word.replace("!","").replace("?","").replace(".","").replace(",","")
        count[word]=count.get(word,0)+1
    return count
print(word_count("Cat dog cat."))
def group_by_first_letter(words):
    gropus=dict()
    for word in words:
        gropus.setdefault(word[0],[]).append(word)
    return gropus
print(group_by_first_letter(["apple", "avocado", "banana"]))

def reverse_words(sentence):
    reversed_words=sentence.split()[::-1]
    new_sentence=" ".join(reversed_words)
    return new_sentence
print(reverse_words("hello brave world"))

def is_anagram(a,b):
    count=dict()
    a=a.lower().replace(" ","")
    b=b.lower().replace(" ","")
    for letter in a:
        count[letter]=count.get(letter,0)+1
    for letter in b:
        if letter not in count:
            return False
        count[letter]-=1
    for  letter in count:
        if count[letter]!=0:
            return False
    return True

print(is_anagram("Listen", "Silent"))
print(is_anagram("hello", "world"))

assert second_largest([4, 1, 7, 7, 3]) == 4
assert remove_duplicates(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]
assert word_count("Cat dog cat.") == {"cat": 2, "dog": 1}
assert group_by_first_letter(["apple", "avocado", "banana"]) == {"a": ["apple", "avocado"], "b": ["banana"]}
assert reverse_words("hello brave world") == "world brave hello"
assert is_anagram("Listen", "Silent") == True
assert is_anagram("hello", "world") == False
assert second_largest([7, 4, 1]) == 4
assert is_anagram("a b", "ab") == True
print("All tests passed")


        