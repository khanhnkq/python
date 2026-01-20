
from random import choice


class Todo:
    def __init__(self, work, name):
        self.work = work
        self.name = name

    def __str__(self):
        return f"{self.work} has to be done by {self.name}"

class TodoManagement:
    def __init__(self):
        self.todo_list = []

    def getList(self):
        return self.todo_list

    def addTodo(self, todo):
        self.todo_list.append(todo)

    def update(self, todo, viTri):
        self.todo_list[viTri] = todo

    def delete(self, viTri):
        self.todo_list.pop(viTri)

management = TodoManagement()
choice = 0
while choice!="5":
    choice = input("Nhap lua chon")
    if choice == "1":
        for todo in management.getList():
            print(todo)
    if choice == "2":
        name = input("Nhap ten")
        work = input("Nhap cong viec")
        management.addTodo(Todo(work, name))
    if choice == "3":
        viTri = int(input("Nhap vi tri"))
        name = input("Nhap ten moi")
        work = input("Nhap cong viec moi")
        management.update(Todo(work, name), viTri)





