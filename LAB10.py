import csv

input_data =[]
with open('C:\\Users\\Krishna\\Desktop\\python_krishna\\input.csv',mode='r') as file:
    reader =csv.reader(file)
    header =next(reader)
    for row in reader:
        input_data.append(row)
modified_data = []
for row in input_data:
    name,age,city = row
    age = int(age) + 1
    modified_data.append([name,age,city])
with open('output.csv',mode='w',newline="") as file:
    writer =csv.writer(file)
    writer.writerow(header)
    writer.writerows(modified_data) 
import pandas as pd
df = pd.read_csv('input.csv')
print(df)