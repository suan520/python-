# print()输出
print("hello world")
#字符串打印print('   ')
print('1+2')
#简单的数学计算
# 1*2   2**5  8%3
print(1*2)
print(2**5)
print(8%3)

#命名后计算 agg=16   
agg = 16
print(agg)


#while循环
n = 1
while n < 10:
    n = n+1
    print(n)



#for循环
example_list = [1,5,3,4,2,6,78,555]
for i in example_list:
    print(i)


#if语句（条件判断）
x  = 1
y = 2
z = 3
if x>y:
    print("x大于y")

if x<y:
    print("x小于y")

if x<y<z:
    print("x小于y，y小于z")

if x!=y:
    print("x不等于y")


#if ...else语句 否则
if x>y:
    print("x大于y")
else:
    print("x不大于y")


#if ...elif...else语句
if x>y:
    print("x大于y")
elif x<y:
    print("x小于y")
else:
    print("x等于y")


#定义函数 def my_function():
def my_function():
    print('this is function')
    aa=1+2
    print(aa)

my_function()


#函数带参数   def fun(a,b):
def fun(a,b):
    print(a*b)

fun(3,6)
