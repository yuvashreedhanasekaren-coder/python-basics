import json    #Convert Python to JSON (serialize)
data={"name":"yuva","age":20,"skill":["Python","javascript"]}
print(type(data))
json_string=json.dumps(data)   #dumps only for write. convert "dict to string"
print(json_string)
print(type(json_string))


json_data='{"name":"yuva","age":20,"skill":["Python","javascript"]}'
print(type(json_data))
data=json.loads(json_data)     #loads only read. convert "string to dict"
print(data["name"])  #output:yuva
print(type(data))


data={"name":"shree","age":20}
with open('D:\\python_file\\json_data1','w')as f1:
    json.dump(data,f1)


with open('D:\\python_file\\json_data',"r")as f2:
    data = json.load(f2)
    print(data)
    
