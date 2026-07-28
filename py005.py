#zip,lambda,map
a=[1,2,3,4]
b=[5,6,7,8]
zip(a,b)
#可视化list()
list(zip(a,b))
for i,j in zip(a,b):
    print(i/2,j*2)

def fun1(x,y):
    return(x+y)
print(fun1(2,3))

fun2=lambda x,y:x+y
print(fun2(2,3))

print(list(map(fun2,a,b)))