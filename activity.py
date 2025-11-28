
#Audition
while True:
    gender=input("enter gender:")
    age=int(input("enter age:"))
    if age<12:
        print(" eligible for child artist")
    elif age>40:
        if gender=="female":
            print("eligible for mother character")
        elif gender=="male":
            print("eligible for father character")
    elif gender=="female" and 21<= age <=24:
        height=int(input("enter height in feet:"))
        if height>=5:
            female_qualities=input("what are the qualities:")
            if "charming" in female_qualities:
                print("looks like btech student")
                options=input("choose options: a.positive role, b.negative role")
                if options=="a":
                    print("including words expressive eyes should play a vital role")
                elif options=="b":
                    print("more than words expression should speak")
            else:
                print("no such quality needed or no such role is there")
        else:
            print("height should be atleast 5ft")
    elif gender=="male" and 23<= age <=26:
         height=float(input("enter height in feet:"))
         if height>=5.5:
             male_qualities=input("what are the qualities:")
             if "handsome" in male_qualities:
                print("should have elegant looks")
                options=input("choose options: a.Action hero, b.mysterious villan")
                if options=="a":
                    print("should play a lead role")
                elif options=="b":
                    print("should be strong and independent")
             else:
                 print("qualities doesn't match")
         else:
             print("not eligible height should be atleast 5.5ft")
        
                
    
    
    
