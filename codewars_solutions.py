# display number as even or odd
def even_or_odd(number):
    if number % 2 == 0:
        return 'Even'
    else:
        return 'Odd'

# convert number to a string
def number_to_string(num):
    return str(num)
# remove all leading or trailing spaces
def no_space(x):
    return x.replace(" ","")
# count all vowls except y
def get_count(sentence):
    sentc = sentence.lower()
    vowels = "aeiou"
    count = 0
    for char in sentc:
        if char in vowels:
            count += 1
    return count
