# 1)იპოვე 1-100მდე ყველა რიცხვის ჯამი
# total = sum(range(1, 1001))
# print(total)

# 2)დაითვალე 1-100მდე რამდენი კენტი რიცხვია 
# odd_count = 0

# for i in range(1, 101):
#     if i % 2 != 0:
#         odd_count += 1

# print(odd_count)
# 3)იპოვე 1-100მდე ყველა რიცხვის ნამრავლი 
# mult_count = 0

# for m in range(1, 101):
#     mult_count *= m

# print(mult_count)

# 3)დაბეჭდე 1-100მდე ყველა რიცხვი რომელიც იყოფა 3-ზე 
# for l in range(1, 101):
#     if l % 3 == 0:
#         print(l)

# 4)1-100 მდე იპოვე 5-ზე რომელიც იყოფა მათი ჯამი 
# div_5_sum = 0

# for j in range(1, 101):
#     if j % 5 == 0:
#         div_5_sum += j

# print(div_5_sum)
# 5)მომხმარებელს სემოაყვანინე რიცხვი და დაბეჭდე მისი გამრავლების ტაბულა 
n = int(input("enter your number: "))

for v in range (1, 10):
    print(f"{n} * {v}")

# 6)მომხმარებელს შემოაყვანინე რიცხვი სანამ 0-ს არ სეიყვანს მანამ შეაყვანინე
while True:
    num = int(input("enter a numbe: "))
    if num == 0:
        break

# 7)იპოვე 1-100მდე ყველაზე დიდი რიცხვი რომელიც იყოფა 7-ზე 
largest_div7 = 0

for i in range( 1, 101):
    if i % 7 == 0:
        largest_div7 = i

print(largest_div7)

# 8)დაითვალე რამდენი რიცხვია 1-200მდე რომელიც იყოფა 3-ზე და 5-ზე 
count = 0

for i in range (1, 201):
    if i % 3 == 0 and i % 5 == 0:
        count += 1

print(count)

# 9)მომხმარებელს შეაყვანინე რიცხვი და იპოვე რიცხვების ჯამი თუ შეიყვანს 15 გამოუტანდს 1+5=6 
cm = int(input("enter number: "))
sum = 0

while cm > 0:
    x = cm % 10
    sum += x
    cm //= 10

print(sum)
# 10)შექმენი რიცხვის გამოცნობის თამაში და დაიტვალე რამდენჯერ შეიყვანს არასწორად 
secret_num = 7
wrong_guess = 0

guess = int(input("guess number: "))

while guess != secret_num:
    wrong_guess += 1
    print("wrong, again")
    guess = int(input("guess number: "))

print("correct")
print("incorrect guesses: ", wrong_guess)

# 11)1-100 მდე იპოვე ყველა რიცხვის ჯამი რომელიც იყოფა 2-ზე მაგრამ არ იყოფა 3-ზე
toptal = 0

for i in range(1, 101):
    if i % 2 == 0 and i % 3 != 0:
        toptal += i

print(toptal)   
