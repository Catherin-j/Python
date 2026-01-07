def bonus(salary, holidays_worked, night_shifts, complaints):
    sal= 0.1 * salary * 12
    h= 200 * holidays_worked
    n= 100 * night_shifts
    c= 100 * complaints
    Bonus = sal + h + n - c
    print( "Year-End -B onus:",Bonus)
#call the fn    
bonus(50000, 10, 20, 5)