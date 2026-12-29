import json,os
from datetime import datetime
class Task:
    def __init__(self,id,description):
        self.id=id
        self.description=description
class Add_task(Task):
    def __init__(self,id,description,create_time,update_time):
        super().__init__(id,description)
        self.create_time=create_time
        self.update_time=update_time
    def adds(self):
        file_path="task.json"
        current_time=datetime.now().strftime("%d-%m-%Y %I:%M:%p")
        new_data={
            "id":self.id,
            "description":self.description,
            "create_time":self.create_time,
            "update_time":self.update_time
        }
        if not os.path.exists(file_path):
            with open("task.json","w") as file:
                pass
        elif os.path.exists(file_path) and os.path.getsize(file_path) >0:
            with  open("task.json","w") as file:
                data=json.load(file)
            if not isinstance(data,list):
                data=[data]
            data.append(new_data)
            with  open("task.json","w")as file:
                json.dump(data,file,indent=4)
        else:
            with open("task.json","w") as file:
                json.dump([new_data],file,indent=4)
