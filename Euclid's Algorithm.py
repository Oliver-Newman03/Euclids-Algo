#Setting up arrays for residue, quotient and Bezout coefficients
r = []
q = [0, 0]
x = [0, 1]
y = [1, 0]

print("This program will find the greatest common divisor and Bezout coefficients of any two numbers")
#Getting the users input for the 2 numbers
num1 = (int(input(("What is the first number?"))))
num2 = (int(input("And what number would you like to find its greatest common divisor with?")))
print("") #Creates space between inputs and later outputs in the shell

#Finding which number is biggest and appending the residue array in descending magnitude
if num1 > num2:
    r.append(num1)
    r.append(num2)
else:
    r.append(num2)
    r.append(num1)
    
#Creates a loop that will execute the code until the final element in the residue array is zero
while r[(len(r)-1)] != 0:
    r.append((r[(len(r)-2)]) % (r[(len(r)-1)])) #Calculates the residue by computing the modulus: r{k+2} = r{k} mod r{k+1}
    
    #Stops extra 'nonsense values' being created on the final pass when the zero value for the residue is created
    #The length subtractions in the quotient calculations are 1 higher in magnitude to neglect the most recent residue value appended
    #Most recent value appended is r{k+2} which is (len(r)-1) but q needs r{k} and r{k+1} which are (len(r)-3) and (len(r)-2) respectively
    if r[(len(r)-1)] != 0:
        q.append((r[(len(r)-3)]) // (r[(len(r)-2)])) #Calculates the quotient by computing the truncated division: q{k+2} = r{k} div r{k+1}
        x.append((x[len(x)-2])- ((q[len(q)-1]) * (x[len(x)-1]))) #Calculates the Bezout coefficient for the smaller number: x{k+2} = x{k} - q{k+2}*x{k+1}
        y.append((y[len(y)-2])- ((q[len(q)-1]) * (y[len(y)-1]))) #Calculates the Bezout coefficient for the bigger number: y{k+2} = y{k} - q{k+2}*y{k+1}

#Outputting results
print("The gcd("+str(r[1])+","+str(r[0])+") is "+str(r[(len(r)-2)])) #Outputs gcd
print("The Bezout coefficient for",r[1],"is",x[(len(x)-1)]) #Outputs Bezout coefficent for the smaller number
print("The Bezout coefficient for",r[0],"is",y[(len(y)-1)]) #Outputs Bezout coefficent for bigger number
print("Therefore "+str(x[(len(x)-1)])+"*"+str(r[1])+" + "+str(y[(len(y)-1)])+"*"+str(r[0])+" = "+str(r[(len(r)-2)])) #Outputs the values in the form of Bezouts Lemma










