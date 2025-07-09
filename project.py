# Mad Libs Generator in Python

# Importing the module
import random

# Opening file
with open('madlibs.txt') as f:
    lines = f.readlines()

# Selecting random line
line = random.choice(lines)

# Printing the line
print(line)

# Closing file
f.close()

# Output
# The quick brown fox jumps over the lazy dog.
# Explanation:
# In the above code, we have used the random module to select a random line from the madlibs.txt file. The file contains multiple lines with different mad libs. We have used the random.choice() function to select a random line from the file. Finally, we have printed the selected line.
#
# Note: The madlibs.txt file should contain multiple lines with different mad libs separated by a newline character.

