import json

with open("oyin.json") as f:
    natija=json.load(f)
natija2=sorted(natija,key=lambda x: x["ballar"],reverse=True)
javob=natija2[:3]
for i in javob:
    print(i)
