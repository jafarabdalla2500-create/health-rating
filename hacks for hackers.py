import random
print("This is a console based health rating app")
print()
print("Answer the following questions and a general health rating out of 10 would be given.")
health= 0
feedbacks = []


while True:


    #Sleep

    sleep = int(input("How many hours do you sleep: "))
    if 7<=sleep<=9:
        health+=2
        feedbacks.append("Your sleep duration is ideal and supports good overall health.")
    elif sleep ==0:
        health += 0
        feedbacks.append("Not getting sleep can seriously harm your physical and mental well-being.")
    else:
        health += 1
        feedbacks.append("Your sleep duration is not optimal and could affect your energy and focus.")


    #Exercise

    exercise = int(input("how many hours do you exercise per week: "))
    if 3<=exercise<=5:
        health+=2
        feedbacks.append("Your exercise level is healthy and supports good physical well-being.")
    elif exercise==0:
        health+=0
        feedbacks.append("Lack of physical activity can negatively impact your overall health and energy levels.")
    else:
        health+=1
        feedbacks.append("Your exercise level could be improved to better support your health.")


    #Stress

    stress = int(input("Can you rate your stress levels out of 10: "))
    if 0<=stress<=3:
        health+=2
        feedbacks.append("Your stress level is low and well-managed.")
    elif 4<=stress<=6:
        health+=1
        feedbacks.append("Your stress level is moderate and could benefit from better stress management.")
    else:
        health+=0
        feedbacks.append("High stress levels may negatively affect your mental and physical well-being.")


    #Diet

    diet = int(input("How healthy is your diet out of 10: "))
    if 8 <= diet <= 10:
        health += 2
        feedbacks.append("Your diet is healthy and well-balanced.")
    elif 4 <= diet <= 7:
        health += 1
        feedbacks.append("Your diet is moderately healthy but could be improved.")
    else:
        health += 0
        feedbacks.append("Your diet may be lacking in important nutrients and balance.")


    #Water

    water = int(input("How many glasses of water do you drink per day:"))
    if 8<=water<=13:
        health+=2
        feedbacks.append("Your hydration level is good and supports overall health.")
    elif 4<=water<=6:
        health+=1
        feedbacks.append("Your water intake is moderate and could be increased.")
    else:
        health+=0
        feedbacks.append("Your hydration level is not ideal and may affect your energy and health.")
    break
print()
print(f"Your health score is {health}/10 ")
print()
for i in range(4):
    if len(feedbacks) == 0:
        break
    feedback= random.choice(feedbacks)
    feedbacks.remove(feedback)
    print(f"*{feedback}")