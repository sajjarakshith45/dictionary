Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#dictionary

#dict{}

a={"name:"rakshith","year":2026,"month":"may"}
   
SyntaxError: unterminated string literal (detected at line 1)
a={"name":"rakshith","year":2026,"month":"may"}
   
print(a)
   
{'name': 'rakshith', 'year': 2026, 'month': 'may'}
type(a)
   
<class 'dict'>
a={"name","year","month"}
   
type(a)
   
<class 'set'>
a={"name":"rakshith","year":2026,"month":"may"}
   
a["name"]
   
'rakshith'

a.keys()
   
dict_keys(['name', 'year', 'month'])
a.values()
   
dict_values(['rakshith', 2026, 'may'])
a.items()
   
dict_items([('name', 'rakshith'), ('year', 2026), ('month', 'may')])

a={"date":19,"month":5,"day":"tuesday"}
   
a.update({"year":2026})
   
a
   
{'date': 19, 'month': 5, 'day': 'tuesday', 'year': 2026}
a.update({"name":"rakshith"},{"city":"vja"})
   
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.update({"name":"rakshith"},{"city":"vja"})
TypeError: update expected at most 1 argument, got 2
a.update({"name":"rakshith","city":"vja"})
   
a
   
{'date': 19, 'month': 5, 'day': 'tuesday', 'year': 2026, 'name': 'rakshith', 'city': 'vja'}

#setdefault()
   
a={"city":"vja"}
   
a.setdefault("name","rakshith")
   
'rakshith'
a
   
{'city': 'vja', 'name': 'rakshith'}

#pop()
   
a={"college":"kl","branch":"csit"}
   
a.pop()
   
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("name")
   
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a.pop("name")
KeyError: 'name'
a.pop("college")
   
'kl'
a
   
{'branch': 'csit'}

#popitem()
   
a={"name":"rakshith","gmail":"sajjarakshith123@gmail.com"}
   
a.popitem()
   
('gmail', 'sajjarakshith123@gmail.com')
a
   
{'name': 'rakshith'}

#copy()
   
a={"city":"vja","state":"ap"}
   
a.copy()
   
{'city': 'vja', 'state': 'ap'}

#get()
   
a.get("city")
   
'vja'
a
   
{'city': 'vja', 'state': 'ap'}

#clear()
   
a.clear()
   
a
   
{}

#update()
   
b={}
   
b.update({"name":"rakshith"})
   
b
   
{'name': 'rakshith'}
a={"idnos":[12,13,14],"names":["rakshith","ram","ramu"],"marks":[90,70,80]}
   
print(a)
   
{'idnos': [12, 13, 14], 'names': ['rakshith', 'ram', 'ramu'], 'marks': [90, 70, 80]}
type(a)
   
<class 'dict'>
a.keys()
...    
dict_keys(['idnos', 'names', 'marks'])
>>> a.values()
...    
dict_values([[12, 13, 14], ['rakshith', 'ram', 'ramu'], [90, 70, 80]])
>>> a.items()
...    
dict_items([('idnos', [12, 13, 14]), ('names', ['rakshith', 'ram', 'ramu']), ('marks', [90, 70, 80])])
>>> 
>>> a={"name":"rakshith","city":"vja","name":"rakshith"}
...    
>>> print(a)
...    
{'name': 'rakshith', 'city': 'vja'}
>>> a={"name":"rakshith","city":"vja","name":"rak"}
...    
>>> print(a)
...    
{'name': 'rak', 'city': 'vja'}
>>> a={"name":"rakshith","city":"vja","name1":"rak"}
...    
>>> a
...    
{'name': 'rakshith', 'city': 'vja', 'name1': 'rak'}
