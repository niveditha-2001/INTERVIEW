# #leap year
# year=int(input('enter the year'))
# if year%100==0:
#     if year%400==0:
#         print("leap year")
#     else:
#         print("not leap year")
# else:
#     if year%4==0:
#         print("leap year")
#     else:
#         print("not leap")

# l=eval(input('enter the list'))
# s=0
# for i in l:
#     if i==10:
#         break
#     else:
#         s+=i
# print(s)

# l=eval(input('enter the list'))
# n=int(input('enter the num'))
# s=0
# for i in l:
#     if s+i>n:
#         break
#     else:
#         s+=i
# print(s)

# def freq(l):
#     c=l.count(l[0])
#     v=l[0]
#     for i in range(1,len(l)):
#         if l.count(l[i])>c:
#             c=l.count(l[i])
#             v=l[i]
#     print(v)
# freq([1,2,3,1,2,4,5,6])

# n=1234
# res=0
# i=0
# while i<n:
#     ld=n%10
#     res=res*10+ld
#     n=n//10
# print(res)

# n=12345
# res=0
# i=0
# while i<n:
#     ld=n%10
#     res=res+ld
#     n=n//10
# print(res)

# def fact(n):
#     res=1
#     for i in range(1,n+1):
#         res*=i
#     return res
# def find(n):
#     for i in str(n):
#         print(fact(int(i)))
# find(1234)

# def sam(d,k):
#     for i in d:
#         if k in i:
#             print(i[k])
# sam([{'a':10,'b':20,'c':30}],'c')

# def sam(l,n):
#     for i in range(len(l)):
#         if l[i]==n:
#             return i
#             break
# print(sam([2,4,1,3,8,1],8))

# def sam(a,b):
#     a,b=b,a
#     print(a,b)
# sam(10,20)

# # without using 3rd variable swapping the values
# def sam(a,b):
#     a=a+b
#     b=a-b
#     a=a-b
#     print(a,b)
# sam(3,6)

# def sam(s):
#     c=0
#     for i in s:
#         if 'A'<=i<='Z':
#             c+=1
#     return c==2
# print(sam('APple'))

# def sam(n):
#     if n&1==0:
#         return 'even'
#     return 'odd'
# print(sam(11))
# print(sam(12))

# def sam(a,b):
#     while b!=0:
#         d=a&b
#         a=a^b
#         b=d<<1
#     return a
# print(sam(4,2))

# def sam(l):
#     for i in l:
#         if len(i)>=2:
#             print(i[1])
# sam([(1,2),(3,4),(5,6),(7,8),(9,10)])

# def sam(l,ch):
#     out=[]
#     for i in l:
#         out+=[i.count(ch)]
#     print(out)
# sam(['apple','banana','orange'],'a')

# l=[4,34,43,23,50]
# n=int(input('Enter the largest num which you want'))
# out=[]
# for i in range(n):
#     max_val=float('-inf')
#     for j in l:
#         if j not in out and j>max_val:
#             max_val=j
#     out.append(max_val)
# if n<=len(l):
#     print(f'{n} largest no:',out[-1])
# else:
#     print("invalid")

# http://127.0.0.1:5000/
# def sam(l,out=set()):
#     for i in l:
#         for j in i:
#             out.add(j)
#     return out
# print(sam([{1,2,3},{1,3,4},{4,1}]))

# def sam(l,k):
#     for i in l:
#         if k in i:
#             print(f'{k} is present in {i}')
#         else:
#             print(f'{k} is not present in {i}')
# sam([{'a':1,'b':2},{1:2,5:25}],'a')

# def sam(l):
#     for i in l:
#         if i==[]:
#             return 'yes empty list is there'
#     return 'no'
# print(sam([[1,2,3],[],[9,8,10]]))

# def sam(n,out=''):
#     for i in range(1,n+1):
#         # print(i,end="")
#         out+=str(i)
#     print(out)
# sam(5)

# # s='AbCB71'
# # out={}
# def sam(s,out={}):
#     for i in s:
#         if 'A'<=i<='Z':
#             if ord(i)%2==0:
#                out[i]=(i,ord(i))
#             else:
#                 out[i]=ord(i)
#         elif 'a'<=i<='z':
#             out[i]=i
#     print(out)
# sam('AbCB71')

# # l=[1,2,3,4,5,6]
# # out={'even':[2,4,6],'odd':[1,3,5]}
# def sam(l):
#     out={'even':[],'odd':[]}
#     for i in l:
#         if i%2==1:
#             out['odd']+=[i]
#         else:
#             out['even']+=[i]
#     print(out)
# sam([1,2,3,4,5,6])

# def sam(l,out={}):
#     out1=[]
#     out2=[]
#     for i in l:
#         if i%2==0:
#             out1+=[i]
#             out['even']=out1
#         else:
#             out2+=[i]
#             out['odd']=out2
#     print(out)
# sam([1,2,3,4,5,6])

# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def main(l):
#     for i in range(0,len(l)):
#         if prime(l[i])==True:
#             return i
# print(main([8,6,3,2,4,5]))

# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def sam(l,out=[]):
#     for i in l:
#         d={}
#         for j in i:
#             if prime(i[j])==True:
#                 d[j]=i[j]
#         out+=[d]
#     print(out)
# sam([{'a':5,'b':6,'c':13},{'d':4,'e':45,'f':3}])

# # l=[10,'abc',321,5+5j]
# # out=[1,294,6]
# def sam(l,out=[]):
#     for i in l:
#             if type(i)==int:
#                 s=0
#                 for j in str(i):
#                     s+=int(j)
#                 out+=[s]
#             elif type(i)==str:
#                 s1=0
#                 for j in i:
#                     s1+=ord(j)
#                 out+=[s1]
#     print(out)
# sam([10,'abc',321,5+5j])

# #count vowels in a string
# def sam(s):
#     c=0
#     for i in s:
#         if i in 'aeiouAEIOU':
#             c+=1
#     print(c)
# sam('apple')

# def fact(n):
#     if n==0:
#         return 1
#     return n*fact(n-1)
# print(fact(6))

# # s='MerRy25 @ChrTsTmas*'
# # out={'MerRy25':'mERrY','@ChrTsTmas*':'cHRtStMAS'}
# def sam(s,out={}):
#     l=s.split()
#     for i in l:
#         w=''
#         for j in i:
#             if 'a'<=j<='z':
#                 w+=j.upper()
#             elif 'A'<=j<='Z':
#                 w+=j.lower()
#         out[i]=w
#     print(out)
# sam('MerRy25 @ChrTsTmas*')


# s='hai hello how are you hai hello hai'
# out={'hai':3,'hello':2,'how':1,'are':1,'you':1}
# def sam(s,out={}):
#     l=s.split()
#     for i in l:
#         out[i]=l.count(i)
#     print(out)
# sam('hai hello how are you hai hello hai')


# # s="Task on process"
# # out={'Task':'process','on':'on','process':'Task'}
# def sam(s,out={}):
#     l=s.split()
#     rev=l[::-1]
#     for i in range(len(l)):
#             out[l[i]]=rev[i]
#     print(out)
# sam("Task on process")

# # s='aGUfh554*^4hkG89%4'
# # out={'GUG':3,'afhhk':5,'5544894':7,'*^%':3}
# def sam(S):
#     u,l,n,s='','','',''
#     for i in S:
#         if 'A'<=i<='Z':
#             u+=i
#         elif 'a'<=i<='z':
#             l+=i
#         elif '0'<=i<='9':
#             n+=i
#         else:
#             s+=i
#     print({u:len(u),l:len(l),n:len(n),s:len(s)})
# sam('aGUfh554*^4hkG89%4')

# def sam(n):
#     if len(str(n))==1:
#         return n
#     s=0
#     for i in str(n):
#         s+=int(i)
#     return sam(s)
# print(sam(1234567))
# print(sam(4523))
# print(sam(621))

# # l=[10,15.85,5+5j,'python',100.25]
# # out={15.85:85,100.25:25}
# def sam(l,out={}):
#     for i in l:
#         if type(i)==float:
#             j=str(i)
#             k=j.split('.')
#             out[i]=int(k[-1])
#     print(out)
# sam([10,15.85,5+5j,'python',100.25])

# # s="arjun reddy preeti"
# # out={5:['arjun','reddy'],6:['preeti']}
# def sam(s,out={}):
#     l=s.split()
#     for i in l:
#         if len(i) not in out:
#             out[len(i)]=[i]
#         else:
#             out[len(i)]+=[i]
#     print(out)
# sam("arjun reddy preeti")

# # l=['yahoo.in','fb.com','amazon.in','google.com']
# # out={'in':['yahoo.in','amazon.in'],'com':['fb.com','google.com']}
# def sam(l,out={}):
#     for i in l:
#         s=i.split('.')
#         if s[-1] not in out:
#             out[s[-1]]=[i]
#         else:
#             out[s[-1]]+=[i]
#     print(out)
# sam(['yahoo.in','fb.com','amazon.in','google.com'])

# # d={'a':[1,2,3],'b':[3,4,5],'c':[3,5,3,2,1]}
# # out=[('a',1),('a',2),('a',3),('b',3),('b',4),('b',5),('c',3),('c',5),('c',3),('c',2),('c',1)]
# def sam(d,out=[]):
#     for i in d:
#         for j in d[i]:
#             out+=[(i,j)]
#     print(out)
# sam({'a':[1,2,3],'b':[3,4,5],'c':[3,5,3,2,1]})

# l=[['python',2,5+5j],[12,10,5],[5,'hai',7]]
# out=[['python',2,5+5j],[12,10,5]]
# def sam(l,out=[]):
#     for i in l:
#         for j in i:
#             if type(j)==int and j%2==0:
#                 out+=[i]
#                 break
#     print(out)
# sam([['python',2,5+5j],[12,10,5],[5,'hai',7]])


# def factor(n,out=()):
#     for i in range(1,n+1):
#         if n%i==0:
#             out+=(i,)
#     return out
# def find(l,out=[]):
#     for i in l:
#         out+=[factor(i)]
#     print(out)
# find([2,3,4,5,6])


# # d={'a':10,'b':20,'c':10,'d':30,'e':20}
# # out={10:['a','c'],20:['b','e'],30:['d']}
# def sam(d,out={}):
#     l=[]
#     for i in d:
#         if d[i] not in out:
#             out[d[i]]=[i]
#         else:
#             out[d[i]]+=[i]
#     print(out)
# # sam({'a':10,'b':20,'c':10,'d':30,'e':20})


# # n=420
# # out='fourtwozero'
# d={0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine'}
# def sam(n,out=''):
#     for i in str(n):
#         out+=d[int(i)]
#     return out
# print(sam(420))


# d={0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine'}
# def sam(n,s=0,out=''):
#     for i in str(n):
#         s+=int(i)
#     for i in str(s):
#         out+=d[int(i)]
#     return out
# print(sam(420))


# # s='one two three'
# # out=123
# d={'zero':0,'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9}
# def sam(s):
#     l=s.split()
#     out=''
#     for i in l:
#         if i in d:
#             out+=str(d[i])
#     print(out)
# sam('one two three')

# # s='one two three'
# # out=6
# d={'zero':0,'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9}
# def sam(s):
#     l=s.split()
#     out=0
#     for i in l:
#         if i in d:
#             out+=d[i]
#     return out
# print(sam('one two three'))

# # l=[5,4,9,10,16,20,25]
# # out=[4,9,16,25]
# def sam(l,out=[]):
#     for i in l:
#         for j in range(1,i+1):
#             if j*j==i:
#                 out+=[i]
#     print(out)
# sam([5,4,9,10,16,20,25])


# # s='sa2la nam4de e1e cup3'
# # out='e1e sa2la cup3 nam4de'
# def sam(s,d={}):
#     l=s.split()
#     for i in l:
#         res=''
#         for j in i:
#             if '0'<=j<='9':
#                 res+=j
#                 print(res)
#         d[int(res)]=i
#     print(d)
#     keys=list(d)
#     keys.sort()
#     print(keys)
#     l=[]
#     for i in keys:
#         l+=[d[i]]
#     print(l)
#     print(' '.join(l))
# sam('sa2la nam4de e1e cup3')


# def sam(l,out=''):
#     for i in l:
#         if i==i[::-1]:
#             if len(i)>len(out):
#                 out=i
#     print(out)
# sam(['malayalam','gadag','orange'])


# s1='abcdef'     s1='abcdef'      s1='abcdef'
# s2='ab'         s2='ae'          s2='ca'
# out=True        out=True         out=False

# def sam(s1,s2,out=''):
#     for i in s1:
#         if i in s2:
#             out+=i
#     return out==s2
# print(sam('abcdef','ca'))

# # prime
# def sam(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# print(sam(13))

# def fact(n,res=1):
#     for i in range(1,n+1):
#         res*=i
#     print(res)
# fact(4)

# def sam(n,res=0):
#     digit=len(str(n))
#     for i in str(n):
#         res+=int(i)**digit
#     if res==n:
#         return True
#     else:
#         return False
# def find(a,b):
#     for i in range(a,b+1):
#         if sam(i)==True:
#             print(i)
# find(1,1000)

# def perfect(n,res=0):
#     for i in range(1,n):
#         if n%i==0:
#             res+=i
#     if res==n:
#         return True
#     return False
# # print(perfect(7))
# def find(a,b):
#     for i in range(a,b+1):
#         if perfect(i)==True:
#             print(i)
# find(1,1000)

# def fact(n):
#     res=1
#     for i in range(1,n+1):
#         res*=i
#     return res
# def strong(n,s=0):
#     for i in str(n):
#         s+=fact(int(i))
#     return s==n
# def find(a,b):
#     for i in range(a,b+1):
#         if strong(i)==True:
#             print(i)
# find(1,1000)

# def fibonacci(n):
#     a=0
#     b=1
#     if n<0:
#         print("invalid")
#     elif n==0:
#         return 0
#     else:
#         for i in range(0,n+1):
#             print(a,end=' ')
#             c=a+b
#             a=b
#             b=c
# fibonacci(10)

# def isharshad(n):
#     s=0
#     for i in str(n):
#         s+=int(i)
#     return n%s==0
# def find(a,b):
#     for i in range(a,b+1):
#         if isharshad(i)==True:
#             print(i)
# find(1,50)

# # s='This is an important phase of programming'
# # out='This is an tnatropmi esahp of gnimmargorp'
# def sam(s,out=''):
#     l=s.split()
#     for i in l:
#         if len(i)>=5:
#             out+=' '+i[::-1]
#         else:
#             out+=' '+i
#     return out
# print(sam('This is an important phase of programming'))

# # Pattern
# for i in range(1,6):
#     for j in range(1,6):
#         print(str(i)+str(j),end=' ')
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if i>j:
#             print(str(i)+str(j),end=" ")
#     print()

