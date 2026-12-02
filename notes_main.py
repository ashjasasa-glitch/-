from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QListWidget, QLineEdit, QTextEdit, QInputDialog, QHBoxLayout, QVBoxLayout, QComboBox, QListWidgetItem
from PyQt5.QtGui import QColor
import json

app = QApplication([])

COLORS = {"Белый": "#ffffff", "Красный": "#ffcccc", "Зеленый": "#ccffcc", "Синий": "#cce5ff", "Желтый": "#ffffcc"}

try:
    with open("notes_data.json", "r", encoding="utf-8") as file: notes = json.load(file)
except FileNotFoundError:
    notes = {"Добро пожаловать!": {"текст": "Это самое лучшее приложение для заметок!", "теги": ["добро", "инструкция"], "цвет": "Белый"}}
    with open("notes_data.json", "w", encoding="utf-8") as file: json.dump(notes, file, ensure_ascii=False)

notes_win = QWidget()
notes_win.setWindowTitle('Умные заметки')
notes_win.resize(900, 600)

list_notes = QListWidget()
list_notes_label = QLabel('Список заметок')
button_note_create = QPushButton('Создать заметку') 
button_note_del = QPushButton('Удалить заметку')
button_note_save = QPushButton('Сохранить заметку')

color_box = QComboBox()
color_box.addItems(COLORS.keys())

field_tag = QLineEdit('')
field_tag.setPlaceholderText('Введите тег...')
field_text = QTextEdit()
button_tag_add = QPushButton('Добавить к заметке')
button_tag_del = QPushButton('Открепить от заметки')
button_tag_search = QPushButton('Искать заметки по тегу')
list_tags = QListWidget()
list_tags_label = QLabel('Список тегов')

layout_notes = QHBoxLayout()
col_1 = QVBoxLayout()
col_1.addWidget(field_text)
col_2 = QVBoxLayout()
col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)

row_1 = QHBoxLayout()
row_1.addWidget(button_note_create)
row_1.addWidget(button_note_del)
row_2 = QHBoxLayout()
row_2.addWidget(button_note_save)
row_2.addWidget(color_box)

col_2.addLayout(row_1)
col_2.addLayout(row_2)
col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)

row_3 = QHBoxLayout()
row_3.addWidget(button_tag_add)
row_3.addWidget(button_tag_del)
row_4 = QHBoxLayout()
row_4.addWidget(button_tag_search)
col_2.addLayout(row_3)
col_2.addLayout(row_4)

layout_notes.addLayout(col_1, stretch = 2)
layout_notes.addLayout(col_2, stretch = 1)
notes_win.setLayout(layout_notes)

def save_to_file():
    with open("notes_data.json", "w", encoding="utf-8") as file: json.dump(notes, file, ensure_ascii=False)

def draw_notes(data):
    list_notes.clear()
    for k, v in data.items():
        item = QListWidgetItem(k)
        item.setBackground(QColor(COLORS.get(v.get("цвет", "Белый"), "#ffffff")))
        list_notes.addItem(item)

def show_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        field_text.setText(notes[key]["текст"])
        list_tags.clear()
        list_tags.addItems(notes[key]["теги"])
        color_box.setCurrentText(notes[key].get("цвет", "Белый"))

def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]["текст"] = field_text.toPlainText()
        save_to_file()

def change_color():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]["цвет"] = color_box.currentText()
        save_to_file()
        draw_notes(notes)

def screch_note():
    tag = field_tag.text().strip()
    if button_tag_search.text() == 'Искать заметки по тегу' and tag:
        button_tag_search.setText('сбросить поиск')
        draw_notes({k:v for k,v in notes.items() if tag in v['теги']})
    else:
        field_tag.clear()
        button_tag_search.setText('Искать заметки по тегу')
        draw_notes(notes)

def add_note():
    name, ok = QInputDialog.getText(notes_win, "Новая", "Имя заметки:")
    if ok and name.strip():
        notes[name] = {"текст": "", "теги": [], "цвет": "Белый"}
        save_to_file()
        draw_notes(notes)

def del_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        del notes[key]
        field_text.clear()
        list_tags.clear()
        save_to_file()
        draw_notes(notes)

def add_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = field_tag.text().strip()
        if tag and tag not in notes[key]["теги"]:
            notes[key]["теги"].append(tag)
            list_tags.addItem(tag)
            field_tag.clear()
            save_to_file()

def del_tag():
    if list_notes.selectedItems() and list_tags.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = list_tags.selectedItems()[0].text()
        notes[key]["теги"].remove(tag)
        list_tags.clear()
        list_tags.addItems(notes[key]["теги"])
        save_to_file()

notes_win.show()
draw_notes(notes)

list_notes.itemClicked.connect(show_note)
button_note_save.clicked.connect(save_note)
color_box.activated.connect(change_color)
button_tag_search.clicked.connect(screch_note)
button_note_create.clicked.connect(add_note)
button_note_del.clicked.connect(del_note)
button_tag_add.clicked.connect(add_tag)
button_tag_del.clicked.connect(del_tag)

app.exec_()
