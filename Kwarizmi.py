word=100
day=0
while word<1000:
    word=0.98*word
    word+=30
    word=round(word,1)
    day+=1
print(f"Number of days: {day}")




