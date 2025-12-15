print("....WELCOME TO MY QUIZ PROGRAM....")
play=input("DO YPU WANT TO PLAY? ")
if play.lower()!= "yes":
    quit()
else:
    print("LETS GO TO PLAY QUIZE GAME")
score=0
ans=int(input("100*100=? "))
if ans==10000:
    print("WELDONE CORRECT ANSWER LETS GO TO NEXT")
    score+=1
else:
    print("SORRY THE ANSWER WAS INCORRECT TRY NEXT")

ans=int(input("2+3=13\n3+4=25\n4+5=41\nTHAN 5+6=? "))
if ans==61:
    print("WELDONE CORRECT ANSWER LETS GO TO NEXT")
    score+=1
else:
    print("SORRY THE ANSWER WAS INCORRECT TRY NEXT")

ans=int(input("2@3=10\n3@4=17\n4@5=26\nTHAN 5@6=? "))
if ans==37:
    print("WELDONE CORRECT ANSWER LETS GO TO NEXT")
    score+=1
else:
    print("SORRY THE ANSWER WAS INCORRECT TRY NEXT")

ans=int(input("2,6,12,20,30,? "))
if ans==42:
    print("WELDONE CORRECT ANSWER LETS GO TO NEXT")
    score+=1
else:
    print("SORRY THE ANSWER WAS INCORRECT TRY NEXT")

ans=int(input("5+3=40\n6+2=48\n8+4=96\n9+5=? "))
if ans==120:
    print("WELDONE CORRECT ANSWER LETS GO TO NEXT")
    score+=1
else:
    print("SORRY TRY NEXT TIME ")
       
print(F"YOUR TOTAL SOCORE IS {score}")
print(f"YOUR PERCENTAGE {score/5}")
