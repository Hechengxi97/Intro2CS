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




