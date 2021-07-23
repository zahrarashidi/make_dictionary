import tkinter as tk
from tkinter import ttk
import json
import os.path
from collections import OrderedDict

directory = './dictionary.txt'


# functions:
def add_word():
    inputValue1 = textbox_word.get("1.0", "end-1c")
    inputValue2 = textbox_meaning.get("1.0", "end-1c")
    if os.path.exists(directory):
        j_file = open(directory, 'r', encoding="utf-8")
        data = j_file.read()
        dictionary = json.loads(data)
    else:
        dictionary = {}
    if inputValue1 in dictionary.keys():
        textbox_word.delete("1.0", tk.END)
        textbox_meaning.delete("1.0", tk.END)
        label_error = tk.Label(tab1, text="word exists!")
        label_error.pack()
    else:
        dictionary[inputValue1] = inputValue2
        dictionary = OrderedDict(sorted(dictionary.items()))
        dictionary_json = json.dumps(dictionary, indent=4, ensure_ascii=False).encode('utf8')
        with open(directory, 'w', encoding="utf-8") as j_write_file:
            j_write_file.write(dictionary_json.decode())

        textbox_word.delete("1.0", tk.END)
        textbox_meaning.delete("1.0", tk.END)


def cancel_adding():
    textbox_word.delete("1.0", tk.END)
    textbox_meaning.delete("1.0", tk.END)


def search():
    inputValue = textbox_search_word.get("1.0", "end-1c")
    if not os.path.exists(directory):
        label_error = tk.Label(tab2, text="file doesn't exist!")
        label_error.pack()
    else:
        with open(directory, 'r', encoding="utf-8") as j_file:
            data = j_file.read()
            dictionary = json.loads(data)
            if inputValue in dictionary.keys():
                out_text = inputValue + ' : ' + dictionary[inputValue]
                label_out = tk.Label(tab2, text=out_text)
                label_out.pack()
                textbox_search_word.delete("1.0", tk.END)
            else:
                error_text = inputValue + ' doesn\'t exist!'
                label_error = tk.Label(tab2, text=error_text)
                label_error.pack()
                textbox_search_word.delete("1.0", tk.END)


def cancel_searching():
    textbox_search_word.delete("1.0", tk.END)


# set tabs
root = tk.Tk()
root.geometry('300x200')
root.resizable(width=False, height=True)

root.title("make dictionary")
tabControl = ttk.Notebook(root)

tab1 = ttk.Frame(tabControl)
tab2 = ttk.Frame(tabControl)

tabControl.add(tab1, text='add word')
tabControl.add(tab2, text='search')

tabControl.pack(expand=1, fill="both")


# tab 1:
label1 = tk.Label(tab1, text="word:")
label1.pack()
textbox_word = tk.Text(tab1, height=1, width=15)
textbox_word.pack()
label2 = tk.Label(tab1, text="meaning:")
label2.pack()
textbox_meaning = tk.Text(tab1, height=1, width=15)
textbox_meaning.pack()
button_add_word = tk.Button(tab1, height=1, width=10, text="add word",
                            command=add_word)
button_add_word.pack()
button_cancel_adding = tk.Button(tab1, height=1, width=10, text="cancel",
                                 command=cancel_adding)
button_cancel_adding.pack()


# tab 2:
label3 = tk.Label(tab2, text="word:")
label3.pack()
textbox_search_word = tk.Text(tab2, height=1, width=15)
textbox_search_word.pack()
button_search_word = tk.Button(tab2, height=1, width=10, text="search",
                               command=search)
button_search_word.pack()
button_cancel_search = tk.Button(tab2, height=1, width=10, text="cancel",
                                 command=cancel_searching)
button_cancel_search.pack()


# run:
root.mainloop()
