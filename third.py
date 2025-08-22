class cl:
    role="cs"
    lang="python"
    
    # def getData(self):
    #     print(f"role is {self.role} and language is {self.lang}")
        
    @staticmethod
    def getData():
        print(f"role is {cl.role} and language is {cl.lang}")
    
    
    def __init__(self, name, id):
        self.name=name
        self.id=id

        # print("Dunder method. __init__ method is automatically called.")
        

s1=cl("ansh",12)         #object
# print(s1.name,s1.id)

# s1.getData()            #same as cl.getData(s1) 



class calc:
    def __init__(self,n):
        self.n=n
    
    def sum(self):
        print(self.n+self.n)


c=calc(3)
c.sum()