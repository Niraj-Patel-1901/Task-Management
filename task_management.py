import json,os
from datetime import datetime
file_path="task.json"
current_time=datetime.now().strftime("%d-%m-%Y %I:%M:%p")
class Task:
    def __init__(self,id,description):
        self.id=id
        self.description=description
class Add_task(Task):
    def __init__(self,id,description,status):
        super().__init__(id,description)
        self.status=status
    def adds(self):
        file_path="task.json"
        current_time=datetime.now().strftime("%d-%m-%Y %I:%M:%p")
        new_data={
            "id":self.id,
            "description":self.description,
            "status":self.status,
            "create_time":current_time,
            "update_time":current_time
        }
        # if not os.path.exists(file_path):
        #     with open("task.json","w") as file:
        #         pass
        if os.path.exists(file_path) and os.path.getsize(file_path) >0:
            with  open("task.json","r") as file:
                data=json.load(file)
            if not isinstance(data,list):
                data=[data]
            data.append(new_data)
            with  open("task.json","w")as file:
                json.dump(data,file,indent=4)
        else:
            with open("task.json","w") as file:
                json.dump([new_data],file,indent=4)
class Update_task(Task):
    def __init__(self,status,id=None,description=None):
        super().__init__(id,description)
        self.status=status
    def update(self):
        current_time=datetime.now().strftime("%d-%m-%Y %I:%M:%p")
        if not os.path.exists(file_path) or os.path.getsize(file_path)==0:
            print("task is not created")
            return 
        else:
            with open("task.json","r") as file:
                data=json.load(file)
            for items in data:
                if (self.id is not None and items["id"]==self.id) or (self.description is not None and items["description"].lower().strip().replace(" ","")==self.description.lower().strip().replace(" ","")):
                    items["status"]=self.status
                    items["update_time"]=current_time
                    with open("task.json","w") as file:
                        json.dump(data,file,indent=4)
                    print("task updated successfully")
                    return
            print('task nahi bhetla')
            return 

class Delete_task(Task):
    def __init__(self,id=None,description=None):
        super().__init__(id,description)
    def delete(self):
        if not os.path.exists(file_path) or os.path.getsize(file_path)==0:
            print("No task to delete")
            return 
        else:
            with open("task.json","r") as file:
                data=json.load(file)
            for items in data:
                if (self.id is not None and items["id"]==self.id) or (self.description is not None and items["description"].lower().strip().replace(" ","")==self.description.lower().strip().replace(" ","")):
                    data.remove(items)
                    with open("task.json","w") as file:
                        json.dump(data,file,indent=4)
                    print("task deleted successfully")
                    return
            print("task nahi mila")
            return 

print("**********Welcome Niraj***********")
print("choose option")
print("1.add task")
print("2.update task")
print("3.delete task")
print('0. Exist')

def operation(choice):
    if choice == '1':
        print("enter id,description,status")
        id=int(input('enter id: '))
        des=input('enter description: ')
        status=input('enter status: ')
        c=Add_task(id,des,status)
        c.adds()
    elif choice=='2':
        status=input('enter status: ')
        id_or_desc=input('enter id or description for search: ')
        try:
            id=int(id_or_desc)
            c=Update_task(status,id)
            c.update()
        except:
            desc=id_or_desc
            c=Update_task(status,description=desc)
            c.update()
    elif choice =='3':
        id_or_desc=input('enter id or description for search: ')
        try:
            id=int(id_or_desc)
            c=Delete_task(id)
            c.delete()
        except:
            desc=id_or_desc
            c=Delete_task(description=desc)
            c.delete()
    else:
        print('invalid operation')
choice=input('enter a operation to perform: ')
while choice!="0":
    operation(choice)
    print("choose option")
    print("1.add task")
    print("2.update task")
    print("3.delete task")
    print('0. Exist')
    choice=input('enter a operation to perform: ')
