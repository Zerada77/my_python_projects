# task = []
# print("""1-add a task
# 2-show the tasks
# 3-delte a task
# 4-exit""")
# while True:
#     try:
#         ques1 = int(input("please choose between them: "))
#         if ques1 == 1:
#             ques2 = input("Enter your task here: ")
#             task.append(ques2)
#             print("done")
#         elif ques1 == 2:
#             if not task:
#                 print("no tasks yet")
#             else:
#                 for n,i in enumerate(task,start=1):
#                   print(f"{n}-{i}") 
#         elif ques1 == 3:
#             ques3 = int(input("enter index of the task: "))
#             if 1<= ques3 <= len(task):# meaning here that ques3 not smaller than one and not bigger than the len of tasks
#                 removed = task.pop(ques3-1)
#                 print(f"{ques3} deleted.")
#         elif ques1 == 4:
#             print("quit")
#             break
#         else:
#             print("please choose between (1/4) only")
#     except ValueError:
#         print("please enter integer numbers only")

class task_class:
    def __init__(self):
        self.task_list = []
        self.deleted_task_list = []
    def add_task(self,task):
        self.task_list.append(task)
    def show_task(self):
        return self.task_list
    def delete_task(self):
        ques = input("enter which task u want to delete: ")
        self.task_list.remove(ques)
        self.deleted_task_list.append(ques)
        return f"those are the deleted tasks {self.deleted_task_list}"

first = task_class()
first.add_task("programming")
first.add_task("gym")
first.add_task("language")
first.add_task("ahmed")
first.add_task("ali")
first.delete_task()
print(f"{first.delete_task()}")
print(f"those tasks has addded {first.show_task()}")