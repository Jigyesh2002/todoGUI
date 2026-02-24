from cProfile import label

import FreeSimpleGUI as sg
import function
import time
import os
sg.theme("Darkred1")
if not os.path.exists('todos.txt'):
    with open('todos.txt', 'w') as f:
        pass
clock = sg.Text("",key="clock")
label = sg.Text("Enter a todo")
input_text = sg.InputText(tooltip="Enter a todo",key="todo")
add_button = sg.Button("Add")
edit_button = sg.Button("Edit")
delete_button = sg.Button("Delete")
exit_button = sg.Button("Exit")
list_box = sg.Listbox(values=function.read_todo(),size= (45,10),enable_events=True,key="todos")
window = sg.Window("My Todos App ",
                   layout = [[clock],
                             [label,input_text,add_button],
                             [list_box],
                             [edit_button,delete_button,exit_button]],
                   font= ("Arial",14))

while True:
    event, value = window.read(timeout=200)
    window["clock"].update(value=time.strftime("%d %b,%Y %H:%M:%S %p"))
    match event:
        case "Add":
            todos = function.read_todo()
            new_todo = value['todo'] + "\n"
            todos.append(new_todo)
            function.write_todo(todos)
            window["todos"].update(values= todos)
            window['todo'].update(value="")

        case "Edit":
            try:
                todos = function.read_todo()
                existing_todos = value['todos'][0]
                todos = function.read_todo()
                new = todos.index(value["todos"][0])
                todos[new] = value["todo"] + "\n"
                function.write_todo(todos)
                window["todos"].update(todos)
                window["todo"].update(value="")
            except IndexError:
                sg.popup("pleace select a todo to exit ", font=("Arial", 14))
        case "Delete":
            try:
                todos = function.read_todo()
                todos_to_delete = (value["todos"][0])
                todos_to_delete_index = todos.index(todos_to_delete)
                todos.pop(todos_to_delete_index)
                function.write_todo(todos)
                window["todos"].update(values=todos)
                window["todo"].update(value="")
            except IndexError:
                sg.popup("please select a todo to delete ", font=("Arial", 14))
        case "Exit":
            break

        case "todos":
            window["todo"].update(value["todos"][0])

        case sg.WINDOW_CLOSED:
            break


window.close()