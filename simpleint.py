def simple_interest(P ,R ,T )  :

    Interest=(P*R*T)/100
    return Interest
    #print("simple interst :" ,Interest)
#simple_interest(1000.0,5.0,2.0)    
P = float(input("Enter Principal Amount: "))
R = float(input("Enter Rate of Interest (% per year): "))
T = float(input("Enter Time (in years): "))
SI=simple_interest(P,R,T)
print(f"Simple Interest: {SI}")