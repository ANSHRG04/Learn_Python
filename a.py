import random

def game():
    score = random.randint(1,100)
    with open("a.txt","r+") as f:
        highscore=f.read()
        if(highscore=="" or int(highscore)<score ):
            f.seek(0) 
            f.write(str(score))
    return score

# print("your score is: ",game())





def get_Line():
    with open("b.html") as c:
        lines=c.readlines()
        line_no=1
        for line in lines:
            if "python" in line:
                print(line_no)
                break
            line_no+=1
        else:
            print("not found")
            
# get_Line()