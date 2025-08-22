#Reger - Regular Expression

import re

regex = "[a-z][A-Z][0-9]" # for range
startswith = "^A"
endswitch = "A$"


regex = '[A-Za-z]{2,25}\s[A-Za-z]{2,25}'

string =  "Rutuja"
if re.match(regex,string):
    print