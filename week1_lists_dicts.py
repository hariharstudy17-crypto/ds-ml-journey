subjects = ['Core Java', 'Computer Networks', 'Software Engineering']
subjects.append('Mathematical Modelling')
marks = {'Core Java':90,'Computer Networks':100,'Software Engineerfing':56,'Mathematical Modelling':39}
marks['Core Java']=92

mark=marks.get('Data Science', 'Not Enrolled Yet')
print("Total Subjects:",len(subjects))
print("Data Science:",mark)

s=sum(marks.values())
avg = s/len(subjects)
print("Average mark:",avg)