word=100
day=0
while word<1000:
    word=0.98*word
    word+=30
    word=round(word,1)
    day+=1
print(f"Number of days: {day}")

total=0
count=0
shopping_list=[4,5,18,32,27,19]
for i in shopping_list:
    print(i)
    total+=i
    if i>=10:
      count+=1
average=total/len(shopping_list)
print(total)
print(average)
print(count)

words=["bus","box","city","day","cat","buzz","child","mouse"]
irregular_words={"child":"children","mouse":"mice"}
purals=[]
for word in words:
    if word in irregular_words:
        print(word,irregular_words[word])
        purals.append(irregular_words[word])
    elif word[-1] in ["s","x","z"] :
        print(word+"es")
        purals.append(word+"es")
    elif word[-1]=="y" and word[-2] not in ["a","e","i","o","u"]:
        print(word[:-1]+"ies")
        purals.append(word[:-1]+"ies")
    else:
        print(word+"s")
        purals.append(word+"s")
    print(purals)

    
    for i in purals:
        vowels=0
        for letter in i:
            if letter in ["a","e","i","o","u"]:
                vowels+=1
        print(i,vowels)

    sum=0
    count=0
    for i in purals:
        sum+=len(i)
        count+=1
        if sum>=30:
            break
    print(f"we need {count}purals")
    

   






