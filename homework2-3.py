# ВЫПОЛНЕНИЕ ДОМАШНЕГО ЗАДАНИЯ 2-3 С ВРЕМЕНЕМ И ДАТОЙ А ТАКЖЕ СМЕНА ТЕМЫ
from datetime import datetime as dt
import flet as ft
def main(page: ft.Page):
  page.title = "Homework 2-3"
  page.theme_mode = ft.ThemeMode.DARK
  greeting_text = ft.Text(value="Привет мир!")  

  def button_click(_):
    print(f'привет {name_input.value}')
    name = name_input.value
    greeting_text.value = f'{dt.now().strftime("%Y-%m-%d %H:%M:%S")} Привет {name}!'
    page.update()
  def theme_changed(_):
    if page.theme_mode == ft.ThemeMode.DARK:
      page.theme_mode = ft.ThemeMode.LIGHT
    else:
      page.theme_mode = ft.ThemeMode.DARK
    page.update()
  theme_button = ft.IconButton(icon=ft.Icons.SUNNY, on_click=theme_changed)
  name_input = ft.TextField(label="напиши имя", on_submit=button_click)
  button = ft.ElevatedButton(text="нажми", on_click=button_click)
  page.add(greeting_text,name_input,button,theme_button) 

ft.app(target=main)