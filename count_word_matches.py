def count_word_matches(text, target):

    ##parameters##
    letter_counter =0
    if not text and not target :
        return 0

    if not isinstance(text, str) or not isinstance(target, str) :
        raise TypeError ( "the iput should  be a string")


    for letter in text.split():
        if letter.lower() == target.lower():
            letter_counter += 1
    return letter_counter

print(count_word_matches("The cat sat on the cat", "c"))