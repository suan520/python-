import numpy as np

array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(array)
print('number of dim:',array.ndim)
print('shape:',array.shape)#多少行
print('size:',array.size)#多少个元素


a= np.array([2,23,4],dtype=np.float64)#float64位数
print(a.dtype)#输出位数

b = np.ones((3,4),dtype=np.int16)#创建一个3行4列的全1数组
print(b)

c = np.linspace(1,10,10)#创建一个等差数列，1到10之间，10个数
print(c)