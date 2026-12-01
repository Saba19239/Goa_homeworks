# 1)შექმენი ფუნქცია რომელსაც გადაეცემა რიცხვი დააბრუნე მისი ორმ
print("1----------------------------------")

def double(h):
    return h * 2

print(double(5))

# 2)შექმენი ფუნქცია რომელიც შეამოწმებს რიცხვი დადებითია უარყოფილი თუ 0-ლი  
print("2----------------------------------")

def check_num(n):
    if n > 0:
        print("positive")
    elif n < 0:
        print("negative")
    else:
        print("zero")
# 3)შექმენი ფუნქცია რომელსაც გადაეცმეა 2 რიცხვი და დაააბრუნებს მათჯამს 
print("1----------------------------------")

def sum_nums(g, c):
    return g * c

print(sum_nums(5, 3))
# 4)იპოვე 2 რიცხვიდან უდიდესი 
a = int(input("enter first number: "))
b = int(input("enter second number: "))

if a > b:
    print(a)
if b > a:
    print(b)

# 5)შეამოწმე რიცხვი ლუწია თუ კენტი 
def even_or_odd(k):
    if k % 2 == 0:
        print("even")
    else:
        print("odd")
# 6)შექენი ფუნქცია რომელიც რიცხვს 10-ს დაუმატებს 
def add_ten(l):
    print(l + 10)
# 7)შეამოწმე რიცხვ იყოფა თუ არა 3-ზე 
def div_three(j):
    if j % 3 == 0:
        print("divisible")
    else:
        print("not divisible")
# 8)შეამოწმე რიცხვი იყოფა თუ არა 2-ზე და ამავდროულად 5-ზე 
def div_two_five(o):
    if o % 2 == 0 and o % 5 == 0:
        print(True)
    else:
        print(False)
# 9)იპოვე 3 რცხვიდან უდიდესი
m = int(input("enter first number: "))
v = int(input("enter second number: "))
r = int(input("enter third number: "))

if m > v and m > r:
    print(m)
elif v > m and v > r:
    print(v)
else:
    print(r)