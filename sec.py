# import first
import first as f
import json

n=[2,42,13,5]
# print(f.calculate(n))


#modes: w,r,a,r+,w+ 
# f=open("C:\\Users\\ansh goel\\Desktop\\python\\p.txt","w")

# f=open("C:\\Users\\ansh goel\\Desktop\\python\\p.txt","a")

# f.write("laksn\nkasbd\nallkjd")
# f.close()

# r=open("C:\\Users\\ansh goel\\Desktop\\python\\p.txt","r")
# with open("C:\\Users\\ansh goel\\Desktop\\python\\p.txt","r") as r:
#     # print(r.read())
#     for line in r:
#         l=line.split(" ")
#         print(len(l[0]))



with open("C:\\Users\\ansh goel\\Desktop\\python\\p.txt","r") as ex:
    count={}
    for line in ex:
        l=line.strip().split(",")
        for n  in l:
            n=n.strip()
            if n.isdigit():
                num=int(n)
                if num in count:
                    count[num]+=1
                else:
                    count[num]=1
# print(count)




a={}
a['tom']={
    "name":"tom",
    "id":12,
    "age":30
}
a['bob']={
    "name":"bob",
    "id":14,
    "age":20
}

b=json.dumps(a)
b=json.loads(b)         #converts the string into a dictionary

# print(a["tom"]["id"])


# for person in a:
#     print(a[person])

