
name = input("What is the name of the exericise: ")
weight = input("What is the amount of weight you used, in LB: ") 
top= int(input("What is the max amount of reps you can do: "))

def reps(top):
    rep1 = input("How many reps did you hit: ")
    while rep1 == "":
        rep1 = input("How many reps did you hit: ")     
    rep1 = int(rep1)

    rep2 = input("How many was your second rep session: ")
    while rep2 == "":
        rep2 = input("How many reps did you hit your second time: ")
    rep2 = int(rep2)

    if rep1 + rep2 >= top:
        return "Increase the weight"
    else:
        return "Keep working a little bit harder"
    

print(f"\n+++++++++++++++\nYou did the {name} exericise, with a weight of {weight}lb, and top weight of {top}lb" + f"\nBased on the amount of reps I would suggest {reps(top)}\n+++++++++++++++ ")
