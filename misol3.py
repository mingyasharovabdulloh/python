import json

with open("fanlar.json") as f:
    natija=json.load(f)
    for i in natija:
        if "Matematika" in i["subjects"]:
            print(i)