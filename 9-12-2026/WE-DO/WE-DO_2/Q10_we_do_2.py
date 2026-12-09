# Course code lookup 

mapping_keywords = {"PY": "Python", "JV": "Java", "DB": "Databases"} 

course_code = input("Enter your course code: ") 
if course_code in mapping_keywords: 
    print(mapping_keywords[course_code]) 
else: 
    print("Not Found.")