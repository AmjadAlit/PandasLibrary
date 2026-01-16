import pandas as pd

# a=pd.Series([1,2,3,4,5,6])
# print(a)
# print(type(a))
# print(a.shape)
# print(a.size)

# a=pd.Series([i for i in range (1,20)])
# print(a)
# print(a.head(5))
# print(a.tail(3))

# a=pd.Series([1,2,3,4])
# b=pd.Series([5,6,7,8])
# c=a._append(b,ignore_index=True)
# # c=b._append(a)
# print(c)

# a={1:'A',2:'B',3:'C'}
# print(a)
# b=pd.Series(a)
# print(b)

# details={'reg':12,'fname':'amjad','lname':'thoombath','age':19,'desigination':'students','course':'data science'}
# b=pd.Series(details)
# print(details)

# a=pd.Series([1,2,3,4,5],dtype=float,index=['a','b','c','d','e'])
# print(a)

a=pd.Series([1,2,3,4,5])
b=pd.Series([6,7,8,9,10])
c=a.add(b)
print(c)
d=b.subtract(a)
print(d)
e=a.multiply(b)
print(e)
f=b.divide(a)
print(f)
