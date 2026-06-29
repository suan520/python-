#全局变量 global    
apple = 100
def fun():
    global a
    a = 20
    return a+100

print(apple)
print(fun())

#局部变量 local


# #读取文件
# text = '\nHello, this is a test file.\nThis   file is used to demonstrate file reading in Python.\n'


# myfile = open('test.txt', 'w')
# myfile.write(text)
# myfile.close()

#class 类
class calculator:
    name = 'good calculator'
    price = 18
    def add(self,a,b):
        print(self.name)
        result = a +b
        print(result)

    def sub(self,a,b):
        result = a - b
        print(result)
    
    def times(self,a,b):
        print(a*b)

    def divide(self,a,b):
        if b == 0:
            print('除数不能为零')
        else:
            print(a/b)

