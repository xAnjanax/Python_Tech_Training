# Percentage Calculator 

exam_score = int(input("Exam Score: "))
max_score = int(input("Maximum Score: "))

percentage = (exam_score / max_score) * 100 

# print(f"{percentage:^6.2f}","%") 
print(("{:^6.2f}".format(percentage)),"%") 

# String formatting specification, to align and format floating point numbers 
# {:^w.pf} -- w - width, p - precision, f - floating point, 
# : - signals start of the specification inside curly braces, 
# ^ - center aligns value within the space 