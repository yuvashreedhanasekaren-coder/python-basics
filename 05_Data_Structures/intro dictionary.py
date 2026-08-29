person={'first_name':'yuva',
       'last_name':'shree',
       'age':20,
       'country':'India',
       'is_married':False,
       'skill':['javascript','React','Node','MangoDB','Python'],
       'address':{'street':'Space street','zipcode':'02210'}
       }
print(type(person))
print(f"{person['first_name']}")
print(f"{person.items()}")
print(f"{person.keys()}")
print(f"{person.values()}")
print(f"{person['skill']}")
'''print(f"{person['skill'][0]}")
print(f"{len(person)}")
print(f"{person['job_item']='IAS'}")
print(f"{person['address']}")
print(f"{person['address']['street']}")
print(f"{person.get('address')}")
print(f"{person['skill'].append('HTML')}")
print(f"{person['skill']}")
print(f"{person['first_name']:'yal'}")
print(f"{person.clear()}")'''

student={'name':'rani',
         'rollno':123,
         'age':12,
         'mark':67.89,
         'subject':['tamil','english','maths']
         }
copy=student.copy()
print("copied value:",copy)



