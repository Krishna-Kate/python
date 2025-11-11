#copy a file 
source_path="C:\\Users\\Admin\Desktop\\krishna_py\\source.txt"
des_path="C:\\Users\\Admin\Desktop\\krishna_py\\copyfile.txt"
with open(source_path,"w") as f1:
    f1.write("I am in Rtmssu")

with open(source_path,"r") as scr:
    data=scr.read()

with open(des_path,"w") as des:
    des.write(data)
    print("file copied succefully!")
    des.close()    