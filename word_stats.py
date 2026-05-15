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

def read_words():
  with open("words.txt") as f:
    for line in f:
      for w in line.split():
        yield w

unique_words = []

for word in read_words():
  unique_words.append(word.lower())
  


# Here's a few other things:
#   - split():  uses a delimiter, default ' '
#   - yield a:  pauses the function, saving the state, best for large datasets
#
# We put the with open inside of a function so we can come back to those lines
# of code. yield works similarily to return, but allows for multiple returns,
# and eliminates the need to store all values in an array
