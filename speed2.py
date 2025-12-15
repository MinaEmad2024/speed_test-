import random


source_letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


source_paragraph = """
Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor.
Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus. 
Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. 
Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a,
venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium. Integer tincidunt. Cras dapibus. 
Vivamus elementum semper nisi. Aenean vulputate eleifend tellus. Aenean leo ligula, porttitor eu, consequat vitae, 
eleifend ac, enim. Aliquam lorem ante, dapibus in, viverra quis, feugiat a, tellus. Phasellus viverra nulla ut metus 
varius laoreet. Quisque rutrum. Aenean imperdiet. Etiam ultricies nisi vel augue. Curabitur ullamcorper ultricies nisi. 
Nam eget dui. Etiam rhoncus. Maecenas tempus, tellus eget condimentum rhoncus, sem quam semper libero, sit amet adipiscing sem
neque sed ipsum. Nam quam nunc, blandit vel, luctus pulvinar, hendrerit id, lorem. Maecenas nec odio et ante tincidunt tempus
Donec vitae sapien ut libero venenatis faucibus. Nullam quis ante. Etiam sit amet orci eget eros faucibus tincidunt. Duis leo. 
Sed fringilla mauris sit amet nibh. Donec sodales sagittis magna. Sed consequat, 
leo eget bibendum sodales, augue velit cursus nunc
"""


source_words = source_paragraph.split(" ")
#print(source_words)
source_letters_easy = [random.choice(source_letters), random.choice(source_letters),  random.choice(source_letters)]
source_sentence_medium = [random.choice(source_words), random.choice(source_words), random.choice(source_words) ]
source_sentence_adv = [random.choice(source_words), random.choice(source_words), random.choice(source_words), random.choice(source_words),
                        random.choice(source_words), random.choice(source_words), random.choice(source_words)]

is_on = True
score = 0
def easy1():
    global is_on, source_letters, source_letters_easy, score
    while is_on:
        print("please write the letters that appears on the screen or press n to exit")
        easy = "".join(source_letters_easy)
        print(easy)
        answer_easy = input().lower()
        print(answer_easy)
        if answer_easy == "n":
            print("Bye")
            print(f"score: {score}")
            is_on = False
            exit()
        elif answer_easy != easy:
            print("try Again")
        else:
            source_letters_easy = [random.choice(source_letters), random.choice(source_letters),  random.choice(source_letters)]
            score += 1
            # easy1()
            
def medium():
    global is_on, score, source_sentence_medium
    while is_on:
        print("please write the letters that appears on the screen or press n to exit")
        m =" ".join(source_sentence_medium)
        print(m)
        answer_m = input()
        # print(answer_m)
        if answer_m == "n":
            print("Bye")
            print(f"score: {score}")
            is_on = False
            exit()
        elif answer_m != m:
            print("try Again")
            
        else:
            source_sentence_medium = [random.choice(source_words), random.choice(source_words), random.choice(source_words) ]
            score += 1
            print(f"score: {score}")
            # medium()


def advanced():
    global is_on, score, source_sentence_adv
    while is_on:
        print("please write the letters that appears on the screen or press n to exit")
        a =" ".join(source_sentence_adv)
        print(a)
        answer_a = input()
        # print(answer_m)
        if answer_a == "n":
            print("Bye")
            print(f"score: {score}")
            is_on = False
            exit()
        elif answer_a != a:
            print("try Again")
            
        else:
            source_sentence_adv = [random.choice(source_words), random.choice(source_words), random.choice(source_words), random.choice(source_words),
                        random.choice(source_words), random.choice(source_words), random.choice(source_words)]
            score += 1
            print(f"score: {score}")
            # advanced()


print("Welcome to Mina Emad Writing Speed Test")
print("please choose the writing speed level" )
print("E for easy, M for medium, A for advanced, N to exit ")
answer = input().upper()
if answer  == "E":
    print("easy is selected")
    easy1()
elif answer =="M":
    print("medium is selected")
    medium()
elif answer == "A":
    print("Advanced is selected")
    advanced()
elif answer == "N":
    print("Bye")
else:
    print("please, Choose E for easy, M for medium, A for advanced, N to exit ")
   