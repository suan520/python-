#导入模块
import time
print(time.localtime())  # 获取当前时间的本地时间

#简称
import time as t
print(t.localtime())  # 获取当前时间的本地时间
print(t.time())  # 获取当前时间的时间戳


#错误处理try
try:
    file = open("test.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("文件未找到")
except Exception as e:
    print(f"发生错误: {e}")
finally:
    if 'file' in locals():
        file.close()