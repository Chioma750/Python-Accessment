# Write a function called find_longest_word(words) that:
# 1. Accepts a list of words.
# 2. Finds the longest word in the list.
# 3. Returns that word.

def find_longest_word(words):
    longest_word = ""

    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word

print(find_longest_word( ["Python", "JavaScript", "Go", "Java"]))
