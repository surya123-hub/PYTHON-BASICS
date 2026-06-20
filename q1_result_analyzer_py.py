def analyze_result(name, roll, marks):
   total=sum(marks)
   average=total/len(marks)
   if average>=90:
      grade='A'
   elif average>=75:
      grade='B'
   elif average>=60:
      grade='C'
   elif average>=40:
      grade='D'
   else:
      grade='Fail'
   print(f"Student: {name} (Roll: {roll})")
   print(f"Total: {total}, Average: {average}")
   print(f"Grade: {grade}")
   failed_subjects=[]
   a=0
   for i in range(len(marks)):
       if marks[i]<40:
          a+=1
          failed_subjects.append(marks[i])
   if(a!=0):
      print(f"Subject below 40 : Subject {a}")
   else:
      print("No subject below 40")
name="Aarav"
roll=101
marks=[88.5, 35.0, 76.0, 92.5, 48.0]

analyze_result(name, roll, marks)

