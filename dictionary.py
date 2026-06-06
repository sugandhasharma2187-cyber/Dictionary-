
    #creating dictionary

sample_dict={"name":"tvisha","age":11,"country":"belgium"}
print(sample_dict,"\n")

#number of items
print(f"total number of items = {len(sample_dict)}")

#accesing values in a dictionary
print(f"\n accesing name: {sample_dict['name']}")
print(f"\n accesing country: {sample_dict['country']}")

#accesing the list of keys only
print(f"\n accesing keys: {sample_dict.keys()}")

#accesing the list of values only
print(f"\n accesing values: {sample_dict.values()}")

#accesing the list of items 
print(f"\n accesing list of key and values: {sample_dict.items()}")
 
#using for loop

for k in sample_dict.keys():
    print(k)

#check if a key exist in a dictionary
item=input("\nenter key to check\n")
if item in sample_dict:
    print(sample_dict[item],"\n")
else:
    print("sorry key does not exist\n")

#adding a key value pair
sample_dict["profesion"]='doctor'
print(sample_dict,"\n")

#DELETING A ITEM FROM A DICTIONARY
del(sample_dict["profesion"])
print(sample_dict,"\n")

#change value in a dictionary
sample_dict["country"]="india"
print(sample_dict,"\n")

#store list as a value in a dictionary
sample_dict["mark"]=[99,100,80,56,100]
print(sample_dict,"\n")

#retrieve an item from a list in a dictionary
print(sample_dict["mark"][2])
