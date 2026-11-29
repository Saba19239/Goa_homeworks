# 1)შექმენი ფუნქცია ფრომელსაც გადაეცემა სია და დაბეჭდე ამ სიიდან ლუწი-კენტი რიცხვების რაოდენობა 
print("1)-----------------------------------")

def countt(numbers):
    even = 0
    odd = 0

    for i in numbers:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1

    print("even", even)
    print("odd", odd)

countt([1, 2, 3, 4, 5, 6])
# 2)შექმენი ფუნქცია რომელსაც გადაეცემა სია და წაშალე ამ სიიდან განმეორებადი რიცხვები მაგალითად თუ სიაში რიცხვი 7 არის ორჯერ წაშალე და დატოვე მხოლოდ 1-თი
print("2)-----------------------------------")

def remove(numberss):
    result = []

    for i in numberss:
        if i not in result:
            result.append(i)

    print(result)

remove([7, 3, 7, 5, 3, 2])
# 3)შექმენი სია რომელშიც არის დადებითი და უარყოფითი რიცხვები დაბეჭდე უარყოფილი და დაბებითი რიცხვების ჯამი ცალ ცალკე 
print("3)-----------------------------------")

numbs = [2, -4, 6, -8, 10, -3]

positive = 0
negative = 0

for i in numbs:
    if i > 0:
        positive += i
    else:
        negative += i

print("positive sum", positive)
print("negative sum", negative)

# 4)შექმენი გამოცნობის თამაში while loop შეინახე ცვლადში რიცხვი მომხმარებელს იქამდე შემოაყვანინე სანამ სწორს არ შემოიყვანს 
print("4)-----------------------------------")

number = 7

guess = int(input("guess nmber: "))

while guess != number:
    guess = int(input("wrong, try again: "))\

print("correct")
    
# 5)შექმენი სია და აიყვენე ყველა რიცხვი ხარისხში 
print("5)-----------------------------------")

numbers = [2, 3, 4, 5]

for i in numbers:
    if i in numbers:
        print(i ** 2)

# 6)შექმენი სია და სიიდან წაშალე ყველა ლუწი რიცხვი 
print("6)-----------------------------------")

numberss = [1, 2, 3, 4, 5, 6, 7, 8]

for i in numberss:
    if i % 2 == 0:
        numberss.remove(i)

print(numberss)

# 7)შექმენი სია და დაბეჭდე მისი ასლი და ასევე შეატრიალე სია
print("7)-----------------------------------")

nums = [1, 2, 3, 4, 5]

copy = numbers.copy()

numbers.reverse()

print("copy:", copy)
print("reverse", nums)

