#
# The purpose of this file is to read in a text file and print out the most common
# word, ignoring caps.
#

# First, open up our file. By default, open()'s second parameter is 'rt'

# The "with" syntax is very similar to a try catch block. No need for f.close()

# A python for loop uses the following
#
# for (some x) in (some array/list):
#
# To make a for loop that iterates 5 times
#
# for i = 0 in range(5):
#
# TO make a for loop over every item in an array
#
# names = ["Savannah", "Nash", "Liam"]
# for name in names:
#
# PRETTY SIMPLE!
#

punc_marks = ['.', ',', ';', '-', ':', '?', '"', '(', ')']
add = True
filename = input("Enter the name of a file (include .txt): ")

with open(filename) as f:
  filedata = f.read()
  for punc in punc_marks:
    filedata = filedata.replace(punc, " ")
    with open(filename, "wt") as wf:
      wf.write(filedata)

def read_words():
  with open(filename) as f:

    for line in f:
      for w in line.split():
        yield w

unique_words = []
unique_words_indexes = []

for word in read_words():

  for uni_word in unique_words:

    # If this is not a unique word

    if word.lower() == uni_word.lower():
      unique_words_indexes[unique_words.index(uni_word)] += 1
      add = False
      break
    else :
      add = True      
  # If this is a unique word

  if add == True:
    print(f"We just added a unique word! {word}")
    unique_words.append(word.lower())
    unique_words_indexes.append(1)


print("\n")
for uni_word in unique_words:
  print(f"Unique Word: {uni_word}")

# Now we have all the frequencies listed, let's find the max

max_freq = 0
best_index = 0

for num in unique_words_indexes:
  if num > max_freq:
    max_freq = num
    best_index = unique_words_indexes.index(num)

print(f"\nThe most frequent word is {unique_words[best_index]}, appearing {max_freq} times")



# Here's a few other things:
#   - split():  uses a delimiter, default ' '
#   - yield a:  pauses the function, saving the state, best for large datasets
#
# We put the with open inside of a function so we can come back to those lines
# of code. yield works similarily to return, but allows for multiple returns,
# and eliminates the need to store all values in an array
