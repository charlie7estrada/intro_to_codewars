#https://www.codewars.com/kata/56bc28ad5bdaeb48760009b0/python

def remove_char(s):
    if len(s) > 2:
        return s[1:-1]
    else:
        return ('')