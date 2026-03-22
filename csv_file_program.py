import csv
def Add_Device():
    f=open("Peripheral.csv","a",newline='')
    handle=csv.writer(f)
    P_id=int(input("Enter the Peripheral ID"))
    P_name=input("Enter Peripheral Name")
    Price=int(input("Enter Price"))
    rec=[P_id,P_name,Price]
    handle.writerow(rec)
    f.close()
    
def Count_Device():
    f=open("Peripheral.csv","r")
    reader=csv.reader(F)
    count=0
    for ele in reader:
        if ele[2]<1000:
            print(ele)
            count+=1
    print(count)
    f.close()

#Question No. 32 of 2024 Question Paper (CSV File related)
#yeh program 2024 Question Paper mein Q.32 ka hai. csv file mein bhi mainly 2 hi functions aate hai jaha ek mein write karna hota hai aur doosre mein read karna hota hai. 
#yaha par add_device function write karne ke liye hai jabki count_device mein read ho rha hai
#is poore program ke pattern ko ache se samjhe aur as it is yaad karein. apko bas question ke according function ka name, file ka name, input kya krna hai, program mein unhi ka use krege aur line no 17 par apko question ke according condition change krni hai
#csv file program mein csv module ko import karna na bhule

