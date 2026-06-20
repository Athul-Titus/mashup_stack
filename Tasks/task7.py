#Attendance Tracking System

attendance = [18,20,19,15,21]
num = 0
total_attend=0
for x in attendance:
    if x >=20:
        print("Full Attendaance")
        num = num+1 
    else:
        print("Not Full Attendance")
        
    total_attend += x  
print("The total attendance is : ",total_attend)  
  
