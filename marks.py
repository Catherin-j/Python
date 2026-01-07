def marks(m1:float ,m2:float ,m3:float):
     total_marks=m1 +m2+m3
     avg_marks= total_marks/3
     print("Total Marks:" , total_marks)
     print("Average Marks:" ,avg_marks )
     
m1=float(input("Enter marks for subject 1: "))
m2=float(input("Enter marks for subject 2: "))
m3=float(input("Enter marks for subject 3s: "))
marks(m1,m2,m3)