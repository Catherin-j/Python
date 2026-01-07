"""my_list=['p','y','t','h','o','n']
print(my_list[-1])# -ve index
list=["happy",[2,0,1,5]]
print(list[0][3])
print(list[1][3])
#range 
#second=list(range(1,5))
#print(second)

#third=list("hi there")
#print(third)
print (3 in[1,2,3,4])
#append add single element to end of the list
#insert at specific index -(2 arg)
#extend to add multiple elements at the end of the list
list=[]
print("initial list",list)
list.append(1)
print(list)
list.append(2)
print(list)
list1=["goodmorming"]
list.append(list1)
print(list)
list.insert(0,[3,5])
print(list)
list.extend(list1)
print(list)
list2=[1 ,2,3,4,5,6]
list2.pop()
list2.remove(1)
#slicing
[:index] to print elements frm begi to a range
[:-index] to print element from end
[index:] to print elements from specific index till the end
[startindex: endindex] to print elementswithin a range,excluding the end index element
[:] to print whole list with the use of slicing
[::1] to print whole list in reverse order
list3=['g','o','o','d','m','o','r','n','i','n','g']
sl=list3[-6:-1]
print(sl)
sl1=list3[::-1]
print(sl1)
# searching
#sorting -sort()
list3.sort()
print(list3)
#list comprehension
a=[2,3,4,5]
res=[val ** 2 for val in a]
print(res)
#accecsor method and mutator method
list1=[2,3]
list2=[2,3]
flag=True
#print(list1==list2)
if  len(list1)==len(list2):
     
         for x in range (len(list1)):
              if (list1 != list2)
                  flag=False
                  break
                  print("false")
#merge 2 list
# concat,extent ,for loop ,star operator

a=[2,4,6,8,10]
a.reverse()#reverse the list
rev=l=list(reversed(a))
print(a)
print(rev)
for x in a:
    avg=sum(a)/len(a)
print(avg)
#tuple is immutable and list is mutable"""
veggie=["celery","beans"]
tuple(veggie)
print(veggie)
    