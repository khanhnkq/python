class Todo:
    def __init__(self, work, name):
        self.work = work
        self.name = name

    def __str__(self):
        return f"{self.work} has to be done by {self.name}"


class List:
    def __init__(self):
        self.todo_list = []

    def addTodo(self, todo):
        self.todo_list.append(todo);


todo1 = Todo("Chores", "Khanh")

ListTodo = List()
ListTodo.addTodo(todo1)

for todo in ListTodo.todo_list:
    print(todo.__str__())
