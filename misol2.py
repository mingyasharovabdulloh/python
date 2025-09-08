import json

with open("Dostlar.json") as f:
    natija=json.load(f)
sum=0
for i in natija:
    sum+=i["age"]
ortacha=sum/len(natija)
print(ortacha)