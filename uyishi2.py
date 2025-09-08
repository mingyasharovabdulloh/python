with open("product_material.txt") as f:
    natija=f.read().split("\n")
    for i in natija:
        i=i.split(",")
        narx=float(i[3][1:])
        if 500<narx<1000:
            print(f"{i[0]} {i[2]}")