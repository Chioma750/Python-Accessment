# Write a function called count_occurrences(words) that accepts a list 
# of words and returns a dictionary showing how many times each word appears.

def count_occurrences(words):
    word_count = {} 

    for word in words:
        if word in word_count:
            word_count[word] = word_count[word] + 1
        else:
            word_count[word] = 1
    return word_count

print(count_occurrences(["apple", "banana", "apple", "orange", "banana", "apple"]))
