import numpy as np
a = np.array([10,20,30,40])
b = np.arange(4) 

print('a:',a)
print('b:',b)
print('a,b:',a,b)
c=a-b
print('c:',c)
d=b**2
print('d:',d)

#进行判断
print('a<30:',a<30)

#数乘 和向量积
e= a*b
print('数乘e:',e)
e_dot = np.dot(a,b)
print('向量积e_dot:',e_dot)