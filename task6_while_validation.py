x = True
while x == True:
    mark= float(input("Enter your Mark : "))
    if mark>=0 and mark<=100:
        x=False
    else: 
        print("invalid input!")
print("Your Valid Mark is ",mark)

# Validation is better handled with while loops than for loops because the number of attempts is unknown in advance; 
# while loops continue until a valid input is received, whereas for loops run a fixed number of times and may not ensure correct input.
