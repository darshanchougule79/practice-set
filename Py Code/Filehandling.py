# import csv
# import os
# print(os.getcwd()) #--------->get the path
#
# os.chdir(r'C:\Users\DELL\Desktop\manual')
# print(os.getcwd())  #----------change directry/folder
#
# os.mkdir('darshanbbn folder')

# os.makedirs('a/b/c') #-------------->it will make nested folder

# print(os.listdir()) #---------->showing folder present in folder

# os.rmdir('darshanbbn folder') #-------------->delete the specific folder

# os.rmdir('a/b/c') #----------> delete nested folder one by one not file

# import shutil
# shutil.rmtree('a') #------->delete permanantly nested folder

# print(os.listdir())

# os.popen('file1.txt') #-------------->to open the file not work on folder

# os.rename('file1.txt','F1.txt') #---------> rename file not folder

# os.remove('file2.txt') #-----------> delete file not folder

# print(os.path.getsize('f1.txt')) #------------>show size of folder and file



#---------------------------->file cration--------------------------------->

# a=open('F1.txt','w')  #----->craeting file
# print(a.mode)  # -------> check mode
# print(a.name)  #----------> file name
# print(a.readable())  #--------->bool
# print(a.writable())  #bool
# a.close()  #   after close it will show all true
# print(a.closed)  #
# file = open("F1.txt", "r")
# content = file.read()
# print(content)
# file.close()
# file=open('darshan123.txt','w')
# file.write('pyhton class ')
# os.popen('darshan123.txt')
# file.writelines(['java class ','sql /n','powerrbi /n'])
# os.popen('darshan123.txt')

# file=open('darshan123.txt','a')
# file.write('good morning \n')
# file.write('good afternoon \n')
# os.popen('darshan123.txt\n')
# file=open('darshan123.txt','r')
# print(file.read(8))

#--------------------------->csv file----------------------------------->
# with open('darsha.csv','w',newline='') as file:  #--->using writer and there types writerow and writerows
#     x=csv.writer(file)
#     x.writerow(["dah","aa","aa","gt","aa","ff","aa"])
#     x.writerows([['darsha','om'],['dj','oj']])
# os.popen('darsha.csv')

# import csv
# with open('demo.csv','w',newline='') as file:
#     s=csv.DictWriter(file,['Name','Age','Gender']) #single writerow
#     s.writeheader() #----------->to see key as a heading
#     s.writerow({'Name':'ok','Age':22,'Gender':'Male'})    #--witerows
#     s.writerows([{'Name':'da','Age':22,'Gender':'Male'},
#                  {'Name':'om','Age':22,'Gender':'Male'},
#                  {'Name':'dj','Age':22,'Gender':'Male'}])
# os.popen('demo.csv')
#
# with open('demo.csv','r') as file:   #--------->reader method
#     f=csv.reader(file)
#     # print(list(f)) #---->with typecasting it show in dictionary format
#     for row in f:
#         print(row)
# import csv
# with open('demo.csv','w',newline='') as file:
#     x=csv.DictWriter(file,['Name','Age','Gender'])
#     x.writeheader()
#     x.writerows([{'Name':'dars','Age':22,'Gender':'Male'},
#                  {'Name':'oke','Age':23,'Gender':'Male'},
#                  {'Name':'maria','Age':24,'Gender':'Male'}])
# os.popen('demo.csv')
#
# with open('demo.csv','r') as file:
#     r=csv.DictReader(file)
#     for row in r:
#         print(row)
#
#------------>tell and seek------------------------>
# import pickle
# x=[10,20,30,40,50]
# a=pickle.dumps(x)
# # print(a)
# s=pickle.loads(a)
# print(s)
#-------------->load and loads and dump and dumps------------------>
# import pickle
# with open('hi.pkl', 'wb') as f:
#     data=pickle.dump(['abs','dfg','fgt'],f)
# # os.popen('hi.pkl')
# with open('hi.pkl', 'rb') as f:
#      data1=pickle.load(f)
#      print(data1)

# 1.Create a file and write "Hello Python" into it
# import os
# os.chdir(r'C:\Users\DELL\Desktop\manual')
# f= open('ass.txt','w')
# f.writelines(["Hello World\n","hello pyhton\n"])
# os.popen('ass.txt')
# # 2.Read and display entire file content
# with open('ass.txt','r') as f:
#     # print(f.read())
#     # print(f.readline())
#     print(f.readlines())
# # 3.Count total number of lines in a file
#     cnt=0
#     for i in f:
#         cnt+=1
#     print(cnt)

#
# 4.Count total words in a file

#
# 5.Count total characters in a file
#
# 6.Count number of uppercase letters
#
# 7.Count number of lowercase letters
#
# 8.Count digits in file
#
# 9.Create CSV file of student data (DictWriter)







