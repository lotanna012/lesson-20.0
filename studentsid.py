student_data={"id1":
{"name":["sara"],  
"class":["grade 9"],
"subject integration":["coding,English,science"]
},

"id2":
{"name":["david"],  
"class":["grade 8"],
"subject integration":["coding,math,physics"]
},

"id3":
{"name":["sara"],  
"class":["grade 9"],
"subject integration":["coding,English,science"]
},

"id4":
{"name":["femi"],  
"class":["grade 9c"],
"subject integration":["biology,literature,chemistry"]
  },
}

result={}

for key,value in student_data.items():
    if value not in result.values():
        result[key]=value

        print(result)


  