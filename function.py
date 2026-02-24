def read_todo(filename="todos.txt"):
    with open(filename,"r") as file:
        todos_list = file.readlines()
    return todos_list
def write_todo(todos,filename="todos.txt"):
    with open(filename,"w") as file:
        file.writelines(todos)

if __name__ == "__main__":
    print(read_todo())
    print("function is working properly")