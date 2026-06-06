dictionary={}
while True:
    print("---Dictionary choices---\n1. edit or add new words\n2. view the definitions of words\n3. remove words\n4. view all words\n5.see if a word exist\n6. exit\n7.clear dictionary")
    choice=int(input("choose a number from 1-6"))
    if choice==1:
       key=input("enter the word: ")
       value=input("enter the meaning: ")
       dictionary[key]=value
       print("word added succesfully")
    elif choice==2:
        word=input("enter the word to know its meaning: ")
        print(dictionary[word])
    elif choice==3:
        delete=input("which word do you want to delete: ")
        del(dictionary[delete])
    elif choice==4:
        print("---Dictionary---\n",dictionary)
    elif choice==6:
        break
    