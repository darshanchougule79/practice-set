# import os
from traceback import print_tb
# from unittest.mock import inplace

import pandas as pd
import numpy as np

# s=pd.read_csv(r"imdb-top-1000.csv")
# # print(s.head())
# print(s.groupby(r'Genre').size().sort_values(ascending=False))
# s=pd.Series([10,20,30,40,50])
# print(s)
#
# data={
# "NAME":["A","B","C","D","E","F"],
# "DEPT":["HR","IT","HR","IT","SALES","HR"],
# "SALARY":[25000,40000,30000,45000,35000
# ,28000]
# }
# df=pd.DataFrame(data)
# print(df)
# print(df.groupby('DEPT'))
# print(df.groupby("DEPT")["SALARY"].mean())
# x=[10,20,30,10,40,50,60]
# y=pd.Series(x,name='marks',index=['A','B','C','D','E','F','G'])
# print(y)
# print(type(y))  #----->it is function type of table series or dataframe
# print(y.ndim)
# print(y.dtype)   #----->type of data in columns  int,float,date,
# print(y.value_counts())
# print(y.index)
# print(y.nlargest(2))
# print(y.nsmallest())
# print(y.cumsum())
# print(y.sort_values(ascending=True))
# print(y.sort_index(ascending=False))
# print(y.agg(['count','mean','std','min','max','std']))
# print(y.describe())
# print(y.where(y>20))
# print(y.mask(y>20))
# print(y.sort_values(ascending=False))


# s=[10,20,None,30,None,50,60]
# y=pd.Series(s)
# print(y[y.isnull()])
# print(y[y.notna()])
#
#------------->Dataframe-----------------<
name=['dars','om','om','ki','kk']
empid=['a1','a2','a3','a4','a5']
sal=[100,200,300,400,500]
yop=[3,4,5,2,4]
info={'NAME':name,'EMPID':empid,'SAL':sal,'YOP':yop}
df=pd.DataFrame(info)
# print(df)
# print(type(df))
# print(df.info())
# print(df.dtypes)
# print(df['NAME'])
# print(df.index)
# print(df.columns)
# print(df.value_counts())
# print(df.describe())
# print(df.info())
# print(df.info())

# print(df.describe(include='all'))
# for i in df.iterrows():
#     print(i)
# print(df.head(2))
# print()
# print(df.tail(2))
# print()
# print(df.sample(2))
# print(df[['NAME','SAL']])
# #
# data = {
#     "Name": ["Ram", "Shyam", "Mohan",'darshan','vishal'],
#     "Age": [20, 22, 21,21,24,],
#     'sub':['py','sql','ss','powerbi','excel'],
#     'sub2':['science','english','hindi','web','java'],
#     'marks':[200,300,400,240,203]}

# df = pd.DataFrame(data)
# print(df)
# print(df.shape)
# print(df.axes)
# print(df.columns)
# print(df.values)
# print(df.index)
# print(df.empty)
# print(df.loc[:2,['Age']])
# print(df.loc[:2,['sub','sub2','marks']])
# print(df.loc[0:2,'Age'])
# print(df.iloc[0:2,2])
# print(df.loc[0:2,'Name'])
# print(df.loc[:3,'Name':'sub'])
# print(df.loc[[0,2,3],['Name','sub']])
# print(df.iloc[0:3,0:4])
# print(df.iloc[:])
# print(df.iloc[[0,1,2],[2,3,4]])


data = {
    "Name": ["Ram", None, "Mohan",'darshan','vishal'],
    "Age": [20, 22, 21,21,None,],
    'sub':['py','sql','ss','powerbi','excel'],
    'sub2':['science','english','hindi',None,'java'],
    'marks':[200,300,400,240,203]}
df=pd.DataFrame(data)
# print(df.dropna(how='any'),inplace=True)
# print(df.fillna(0))
# print(df)
# df['Age']=df['Age'].fillna((df['Age']).mean())
# print(df)
# df['total']=df['Age']+2
# print(df)
print(df.assign(total=df['marks']+20,total2=df['Age']+3))













