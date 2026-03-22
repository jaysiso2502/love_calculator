# love_calculator
A python script that calculates compatibility between two names
 #combining both names into single string 
def calculate_love_score(name1, name2):
    combined_names = name1 + name2
   
 #convert everything into lower case to check if case sensitive
    lower_names = combined_names.lower()

    
    #count the occurence of the letter in "TRUE"
    t = lower_names.count("t")
    r = lower_names.count("r")
    u = lower_names.count("u")
    e = lower_names.count("e")
    first_digit = t + r + u + e 
    
    #count the occurence of the letter in "LOVE"
    l = lower_names.count("l")
    o = lower_names.count("o")
    v = lower_names.count("v")
    e = lower_names.count ("e")
    second_digit = l + o + v + e
    

 #Combining these numbers to make 2 digit number    
    score = str(first_digit) + str(second_digit)
    
    print(score)
    
calculate_love_score("Ajay Sisodiya", "Python")

    
