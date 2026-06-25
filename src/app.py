import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = '2'
import tkinter as tk
from tkinter import messagebox as mb
from tkinter import filedialog as fg
from tkinter import ttk
from PIL import ImageTk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import re
import json
import numpy as np 
from core.pipeline.pipeline_BERT import ComparisonPipelineBERT
from core.text_preprocessing.text_load import TextLoad

root = tk.Tk()
root.title("Сравнение текстов")

root.geometry('1000x900')
image  = ImageTk.PhotoImage(file="src\\design\\icon.png")
image1 = ImageTk.PhotoImage(file="src\\design\\analize.png")
image2 = ImageTk.PhotoImage(file="src\\design\\clear.png")
image3 = ImageTk.PhotoImage(file="src\\design\\settings.png")
image4 = ImageTk.PhotoImage(file="src\\design\\close.png")
image5 = ImageTk.PhotoImage(file="src\\design\\list.png")
image7 = ImageTk.PhotoImage(file="src\\design\\stats.png")
bg = '#151526'
root['bg'] = bg
menu = tk.Menu(root, bg=bg)


selected_val = tk.StringVar(value="Анализ по предложениям")
values4combo = ["Анализ по абзацам", "Анализ по предложениям"]
selected_val1 = tk.StringVar(value="Deep_VK")  
values4model = ["Deep_VK", "Sbert_large"]
max_value_enabled = tk.IntVar(value=0)
global text1, text2, masks, table, similar_table


#функция обработки первичного текста 
def button_load1():
    global text1
    loader = TextLoad
    file_path = fg.askopenfilename()
    if file_path == "":
        mb.showerror("Ошибка", "Выберите файл")
    else:
        text1 = loader.load(file_path)
        label1.insert(1.0, text1)


# функция обработки отредактированного текста
def button_load2():
    global text2
    loader = TextLoad
    file_path = fg.askopenfilename()
    if file_path == "":
        mb.showerror("Ошибка", "Выберите файл")
    else:
        text2 = loader.load(file_path)
        label2.insert(1.0, text2)

# функция кнопки анализа 
def button_cen():
    global text1, text2, masks, selected_val, values4combo, table, similar_table
    # Вытаскиваем значения ключевых переменных

    value_max = max_value_enabled.get()
    similar1 = float(similar_t.get("1.0", tk.END))
    similar2 = float(similar_t1.get("1.0", tk.END))
    if comboboxmod.get() == values4model[0]:
        model_type = 1
    else:
        model_type = 2

    # Анализ по уровню масштаба
    comparator = ComparisonPipelineBERT()

    if combobox.get() == values4combo[0]:
        table, similar_table = comparator.compare_paragraph(text1, text2, 
                                                       similar1, similar2, value_max, model_type)
        colorize_parag(table, text_widget1=label1, text_widget2=label2) 
    else:
        table, similar_table = comparator.compare_sentence(text1, text2, 
                                                                    similar1, similar2, value_max, model_type)
        colorize_sentence(table, text_widget1=label1, text_widget2=label2)

# удаление текста

def button_clear(text_widget):
    for tag in text_widget.tag_names():
        text_widget.tag_remove(tag, "1.0", tk.END)
    text_widget.delete("1.0", tk.END)


#раскраска по абзацам 
def colorize_parag(table, text_widget1, text_widget2):
    with open("src\\design\\colors.json", 'r') as f:
        colors = json.load(f)
    for tag in text_widget1.tag_names():
        text_widget1.tag_delete(tag)
    for tag in text_widget2.tag_names():
        text_widget2.tag_delete(tag)
    # Создаем теги цветов
    for color_id, color_name in colors.items():
        text_widget1.tag_config(color_id, background=color_name)
        text_widget2.tag_config(color_id, background=color_name)
     # Удаляем старые теги
    for tag in text_widget1.tag_names():
        text_widget1.tag_remove(tag, "1.0", tk.END)
    for tag in text_widget2.tag_names():
        text_widget2.tag_remove(tag, "1.0", tk.END)
    # Получаем весь текст
    s1 = text_widget1.get("1.0", tk.END)
    pars1 = s1.splitlines()
    s2 = text_widget2.get("1.0", tk.END)
    pars2 = s2.splitlines()
    for i in range(len(pars1)):
        try: 
            index= table[i].index(1)
            start_index = s1.find(pars1[i])
            start = start_index 
            end = start_index + len(pars1[i])  # Конечная позиция
            
            par2 = pars2[index]
            start_index1 = s2.find(par2)
            start1 = start_index1 
            end1 = start_index1 + len(par2)  # Конечная позиция
            text_widget1.tag_add(i, f"1.0+{start}c", f"1.0+{end}c")
            text_widget2.tag_add(i, f"1.0+{start1}c", f"1.0+{end1}c")
        except ValueError:
            next
        
def colorize_sentence(table, text_widget1, text_widget2):
    with open("src\\design\\colors.json", 'r') as f:
        colors = json.load(f)
    for tag in text_widget1.tag_names():
        text_widget1.tag_delete(tag)
    for tag in text_widget2.tag_names():
        text_widget2.tag_delete(tag)
    # Создаем теги цветов
    for color_id, color_name in colors.items():
        text_widget1.tag_config(color_id, background=color_name)
        text_widget2.tag_config(color_id, background=color_name)
    for color_id, color_name in colors.items():
        text_widget1.tag_config(f'{int(color_id)+40}', background=color_name, font=("Arial", 12, "italic"))
        text_widget2.tag_config(f'{int(color_id)+40}', background=color_name, font=("Arial", 12, "italic"))
     # Удаляем старые теги
    for tag in text_widget1.tag_names():
        text_widget1.tag_remove(tag, "1.0", tk.END)
    for tag in text_widget2.tag_names():
        text_widget2.tag_remove(tag, "1.0", tk.END)
    # Получаем весь текст
    s1 = text_widget1.get("1.0", tk.END)
    s1 = s1.replace("\n", " ")
    s1 = s1.replace('"', " ")
    pars1 = re.split(r'[.!?]\s*', s1)  
    pars1 = [s.strip() for s in pars1 if s.strip()]
    s2 = text_widget2.get("1.0", tk.END)
    s2 = s2.replace('"', " ")
    s2 = s2.replace("\n", " ")
    pars2 = re.split(r'[.!?]\s*', s2)  
    pars2 = [s.strip() for s in pars2 if s.strip()]
    for i in range(len(pars1)):
        try: 
            index= table[i].index(1)
            if i > 79:
                t = i % 80
            else: 
                t= i
            start_index = s1.find(pars1[i])
            start = start_index 
            end = start_index + len(pars1[i])  # Конечная позиция
            text_widget1.tag_add(t, f"1.0+{start}c", f"1.0+{end}c")
            indexes = get_indices(table[i], 1)
            for index in indexes:
                par2 = pars2[index]
                start_index1 = s2.find(par2)
                start1 = start_index1 
                end1 = start_index1 + len(par2)  # Конечная позиция
                text_widget2.tag_add(t, f"1.0+{start1}c", f"1.0+{end1}c")
        except ValueError:
            next

def get_indices(lst, el):
    return [i for i in range(len(lst)) if lst[i] == el]

# 
similar_t = tk.Text(height=1.35, width= 4, background='#22223d', font=("Arial", 11), fg="white")
similar_t.place(x = 335, y = 27)

similar_t1 = tk.Text(height=1.35, width= 4, background='#22223d', font=("Arial", 11), fg="white")
similar_t1.place(x = 375, y = 27)

button_cenn = tk.Button(root, image=image1, command=button_cen,  
                        relief='flat', background=bg)
button_cenn.place(x=420, y=20)

button_i = tk.Button(root, image=image, command=button_load2, 
                     height=30, width=30, relief='flat', background=bg)
button_i.place(x=920, y=20)

button_imp = tk.Button(root, image=image, command=button_load1, 
                     height=30, width=30, relief='flat', background=bg)
button_imp.place(x=20, y=20)



combobox = ttk.Combobox(values=values4combo, height=10, 
                        width=20, font=("Arial", 12), background= bg, foreground=bg, textvariable= selected_val)
combobox.place(x=120, y = 25)
# Добавляем фрейм для первого текстового поля и прокрутки
frame1 = tk.Frame(root)
frame1.place(x=20, y=70, width=450, height=700)


scrollbar1 = tk.Scrollbar(frame1, background='#2a2963')
scrollbar1.pack(side="right", fill="y")

label1 = tk.Text(frame1, height=10, wrap='word', 
                 yscrollcommand=scrollbar1.set,  background='#22223d', font=("Arial", 12), fg="white")
label1.pack(side="left", fill="both", expand=True)

scrollbar1.config(command=label1.yview)


button_clr1 =  tk.Button(root, image=image2, command= lambda: button_clear(label1), 
                     height=32, width=32, relief='flat', background=bg)
button_clr1.place(x = 70, y = 18)


# Добавляем фрейм для второго текстового поля и прокрутки
frame2 = tk.Frame(root)
frame2.place(x=500, y=70, width=450, height=700)

scrollbar2 = ttk.Scrollbar(frame2)
scrollbar2.pack(side="right", fill="y")

label2 = tk.Text(frame2, height=10, wrap='word', 
                 yscrollcommand=scrollbar2.set, background='#22223d', font=("Arial", 12), fg="white")
label2.pack(side="left", fill="both", expand=True)

button_clr2 =  tk.Button(root, image=image2, command=lambda: button_clear(label2), 
                     height=32, width=32, relief='flat', background=bg)
button_clr2.place(x = 868, y = 18)


scrollbar2.config(command=label2.yview)

def settings():

    global max_value_enabled

    root.geometry('1500x900')
    lab1 = tk.Label(text="----- Дополнительные функции -----", font=("Arial", 12, "italic"), justify="center", 
                    foreground="white", background= bg)
    lab1.place(x=1090, y=30)

    max_value_but = tk.Checkbutton(text="Только максимальные значения", variable=max_value_enabled, background= bg, font=("Arial", 12, "italic"), )
    max_value_but.place(x=1090, y=50)

    lab2 = tk.Label(text="Список похожих предложений", font=("Arial", 12, "italic"), justify="center", 
                    foreground="white", background= bg)
    lab2.place(x=1110, y=90)
    frame3 = tk.Frame(root)
    frame3.place(x=1000, y=150, width=450, height=500)

    scrollbar3 = tk.Scrollbar(frame3, background='#2a2963')
    scrollbar3.pack(side="right", fill="y")

    label3 = tk.Text(frame3, height=10, wrap='word', 
                    yscrollcommand=scrollbar1.set,  background='#22223d', font=("Arial", 12), fg="white")
    label3.pack(side="left", fill="both", expand=True)

    frame4 = tk.Frame(root)
    frame4.place(x=1000, y=650, width=450, height=200)


    font = {'family': 'Arial',
        'color':  'white',
        'weight': 'normal',
        'size': 8,
        }
    finally_table = [] 
    for i in range(len(similar_table)):
        row = similar_table[i]
        max_val = np.max(row)
        finally_table.append(max_val)
    finally_table1 = [] 
    similar_table1 = similar_table.transpose()
    for i in range(len(similar_table1)):
        row = similar_table1[i]
        max_val = np.max(row)
        finally_table1.append(max_val)
    f = plt.figure(figsize=(6,5))
    ax = plt.gca()
    ax.set_facecolor(bg) # Фон осей теперь голубой!
    ax.spines['bottom'].set_color('#ffffff')
    #ax.spines['top'].set_color('#ffffff')
    ax.xaxis.label.set_color('#ffffff')
    ax.tick_params(axis='x', colors='#ffffff')

    ax.spines['left'].set_color('#ffffff')
    #ax.spines['right'].set_color('#ffffff')
    ax.yaxis.label.set_color('#ffffff')
    ax.tick_params(axis='y', colors='#ffffff')
    # Меняем цвет фона всей фигуры
    plt.gcf().set_facecolor(bg) # Фон фигуры теперь жёлтый!
    plt.plot(finally_table, label= "Текст 1", color = "#36c0c9")
    plt.plot(finally_table1, label= "Текст 2", color = "#a236c9")
    plt.xlabel("Номер предложения", fontdict=font)
    plt.ylabel("Косинусное сходство", fontdict=font)
    

    canvas = FigureCanvasTkAgg(f, master=frame4)
    canvas.draw()
    canvas.get_tk_widget().pack()

    scrollbar3.config(command=label3.yview)
    def on_selection(event):
        global values4combo
        try:
            text = label1.get(tk.SEL_FIRST, tk.SEL_LAST)
        except tk.TclError:
            return
        if combobox.get() == values4combo[1]:
            s1 = label1.get("1.0", tk.END)
            s1 = s1.replace("\n", " ")
            s1 = s1.replace('"', "")
            pars1 = re.split(r'[.!?]\s*', s1)  
            pars1 = [s.strip() for s in pars1 if s.strip()]
            s2 = label2.get("1.0", tk.END)
            s2 = s2.replace('"', "")
            s2 = s2.replace("\n", " ")
            pars2 = re.split(r'[.!?]\s*', s2)  
            pars2 = [s.strip() for s in pars2 if s.strip()]
            for par in pars1:
                if text == par:
                    index = pars1.index(par)
                    try: 
                        row = table[index].index(1)
                        indexes = get_indices(table[index], 1)
                        label3.delete("1.0", tk.END)
                        for index in indexes:
                            par2 = pars2[index]
                            par2 = par2 +"\n"
                            label3.insert(tk.END, par2)
                        break
                    except ValueError:
                        label3.replace("1.0", tk.END, "Не найдено совпадений")
                else: 
                    label3.replace("1.0", tk.END, "Не найдено совпадений")
        elif combobox.get() == values4combo[0]:
            s1 = label1.get("1.0", tk.END)
            s1 = s1.replace('"', "")
            pars1 = re.split(r'\n', s1)  
            pars1 = [s.strip() for s in pars1 if s.strip()]
            s2 = label2.get("1.0", tk.END)
            s2 = s2.replace('"', "")
            pars2 = re.split(r'\n', s2)  
            pars2 = [s.strip() for s in pars2 if s.strip()]
            for par in pars1:
                if text == par:
                    index = pars1.index(par)
                    try: 
                        row = table[index].index(1)
                        indexes = get_indices(table[index], 1)
                        label3.delete("1.0", tk.END)
                        for index in indexes:
                            par2 = pars2[index]
                            par2 = par2 +"\n"
                            label3.insert(tk.END, par2)
                        break
                    except ValueError:
                        label3.replace("1.0", tk.END, "Не найдено совпадений")
                else: 
                    label3.replace("1.0", tk.END, "Не найдено совпадений")
        else:
            label3.replace("1.0", tk.END, "Не найдено совпадений")

    label1.bind("<<Selection>>", on_selection)

def close_settings():
    root.geometry("1000x800")
    

button_sett = tk.Button(root, image=image3, command=settings, 
                     height=32, width=32, relief='flat', background=bg)
button_sett.place(x=600, y=19)

button_sett_close = tk.Button(root, image=image4, command=close_settings, 
                     height=32, width=32, relief='flat', background=bg)
button_sett_close.place(x=1450, y=19)

comboboxmod = ttk.Combobox(values=values4model, height=10, 
                        width=10, font=("Arial", 12), background= bg, foreground=bg, textvariable= selected_val1)
comboboxmod.place(x=720, y = 25)


root.mainloop()