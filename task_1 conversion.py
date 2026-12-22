Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#int to float ,str ,complex
a=10
c=complex(a)
print(a)
10
a=10
c=complex(a)
print(c)
(10+0j)


a=10
f=float(a)
print(f)
10.0

a=10
s=str(a)
print(repr(s))
'10'

#float to int,complex,str

a=10.1
b=int(a)
print(b)
10

a=10.1
b=complex(a)
print(b)
(10.1+0j)

a=10.1
b=str(a)
print(repr(b)
      )
'10.1'



#complex to int,float,str
a=10+0j
b=int(a)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    b=int(a)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> 
>>> a=10+5j
>>> b=int(a.real)
>>> print(b)
10
>>> 
>>> a=10+5j
>>> b=float(a.real)
>>> print(b)
10.0
>>> 
>>> a=10+5j
>>> b=str(a)
>>> print(repr(b))
'(10+5j)'
>>> 
>>> 
>>> 
>>> #str to int,float,complex
>>> a='10'
>>> b=int(a)
>>> print(b)
10
>>> 
>>> a='10'
>>> b=float(a)
>>> print(b)
10.0
>>> 
>>> a='10'
>>> b=complex(b)
>>> print(b)
(10+0j)
>>> 
