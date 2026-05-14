import json

#1- strings para dicionarios
person = '{"name":"Matheus", "languages":["Python", "JS"]}'
person_dict = json.loads(person)
print(person_dict)

#2- convertendo dicionarios para json
person_json = json.dumps(person_dict)
print(person_json)