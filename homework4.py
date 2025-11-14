def string_to_list(words_str):
    return words_str.split()

print(string_to_list("imagine all the people living life in peace"))
# expected output: ['imagine', 'all', 'the', 'people', 'living', 'life', 'in', 'peace']
print(string_to_list("monday you can fall apart tuesday, wednesday break my heart"))
# expected output: ['monday', 'you', 'can', 'fall', 'apart', 'tuesday', 'wednesday', 'break', 'my, 'heart']
print(string_to_list("fade into you strange you never knew fade into you"))
# expected output: ['fade', 'into', 'you','strange', 'you', 'never', knew', 'fade', 'into', 'you'

#Part 2
def word_occurrence_dict(lyrics):
    word_list = string_to_list(lyrics)
    word_frequency = {}

    for i in range(len(word_list)):
        word = word_list[i]
        if word in word_frequency:
            word_frequency[word].append(i)
        else:
            word_frequency[word] = [i]
    
    return word_frequency

song_1 = "imagine all the people living life in peace"
#Expected outcome: {'imagine':[0], 'all':[1], 'the':[2], 'people':[3], 'living':[4], 'life':[5], 'in':[6], 'peace':[7]}
song_2 = "monday you can fall apart tuesday, wednesay break my heart"
#Expected outcome: {'monday':[0], 'you':[1], 'can':[2], 'fall':[3], 'apart':[4], 'tuesday':[5], 'wednesday':[6], 'break':[7], 'my':[8], 'heart':[9]}
song_3 = "fade into you strange you never knew fade into you"
# expected output: ['fade':[0,7], 'into':[1,8], 'you':[2,4,9],'strange':[4], 'never':[5], 'knew:[6]'
print(word_occurrence_dict(song_1))
print(word_occurrence_dict(song_2))
print(word_occurrence_dict(song_3))
