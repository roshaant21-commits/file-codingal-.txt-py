with open ('Codingal.txt', 'w') as file:
    file.write("Hi! I am Roshaan Tahir and i am 19 years old")
    file.close()

    with open ('Codingal.txt','r') as file:
        data = file.readlines()
        print ("Words in the file are....")
        for line in data:
            words = line.split()
            print (words)
        file.close()
   
   