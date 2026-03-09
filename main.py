def longest_word(text):
    words = text.split()
    longest = ""
    
    for w in words:
        if len(w) > len(longest):
            longest = w
            
    return longest

# misol
print(longest_word("Python dasturlash juda qiziqarli"))
