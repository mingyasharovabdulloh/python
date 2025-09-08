import json

f=open("Dostlar.json","w")

lst=[]

for i in range(3):
    dct={"name": input("Ism kiritng->"),
         "surname": input("Familiya kiritng->"),
          "age": int(input("Yoshini kiritng->"))}
    lst.append(dct)
json.dump(lst,f,indent=4)
f.close()