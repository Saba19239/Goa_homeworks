# 1)შექმენი ფუნქცია რომელიც შეამოწმენს სიტყვა ცარიელია თუ არა 

# 2)დაიტვალე სიტყვაში სიმბოლოების რაოდეობა 
# word = int(input("enter your word: "))
# print(len(word))

# 3)შექმენი ფუნქცია რომელიც მიიღებს სიტყვას და დაბრუნებს მის პირელ ასოს 
# def first_letter(wordd):
#     print(word[0])
# 4)შეამოწმე სიტყვა იწყება თუ არა ასო "a-თი" 
# def start_a(sentence):
#     return sentence.startwith("a")
# 5)შექმენი ფუნქცია რომელიც მიიღებს სიტყვას და მის ყველა ასოს გაადიდებს 
def uppercase(n):
    return n.upper()
# 6)შეამოწმე 2 რიცხვის ჯამი მეტია თუ არა 100-ზე 
def check_sum(a, b):
    return a + b > 100

# 7)შექმენი ფუნქცია რომელსაც გადაეცემა რიცხვი და ამ რიცხვს უარყოფიტად აქცევს
def negative(k):
    return -k

print(negative(5))
# 8)მომხმარებელს შემოაყვანინე ასაკი და სეამოწმე არის თუ არა სრუწლოვანი 
age = int(input("enter your age: "))

if age > 18:
    print("სრულწლოვანი")
else:
    print("არასრულწლოვანი")

# 9)შექმენი ფუნქცია რომელიც რიცხვს 5-ზე გაყოფს და ნაშთს დაააბრუნებს 
def nashti(p):
    return p % 5

# 10)შეამოწმე 2 სიტყვა ერთნაირია თუ არა
def same_word(wrd1, wrd2):
    return wrd1 == wrd2

