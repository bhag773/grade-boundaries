score = int(input("Enter the score :"))
if (score>=102 and score<=140):
    print("You have achieved a Grade A ")
elif (score>=88 and score<102):
    print("You have achieved a Grade B ")
elif (score>=74 and score<88):
    print("You have achieved a Grade C ")
elif (score>=61 and score<74):
    print("You have achieved a Grade D ")
elif (score>48 and score<61):
    print("You have achieved a Grade E ")
else:
    print("You Failed!")
