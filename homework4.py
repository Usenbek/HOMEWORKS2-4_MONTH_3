#реализация удаления последнего элемента из истории
import flet as ft
def main(page: ft.Page):
  page.title = "Домшнее задание 4"
  page.theme_mode = ft.ThemeMode.LIGHT
  greeting_text = ft.Text(value="Дз 4")
  history_text = ft.Text(value="История имен:")
  greeting_history = []

  def button_click(_):
   print(f'введен текст: {text_input.value}')
   name = text_input.value.strip()
   if name:
    greeting_text.value = f"Привет, {text_input.value}!"
    greeting_history.append(name)
    text_input.value = None
    history_text.value = "История имен: \n" + "\n".join(greeting_history)
    page.update()

  def remove_last_name(_):
    if greeting_history: 
     greeting_history.pop(-1)
     history_text.value = "История имен:\n" + "\n".join(greeting_history)
    else:
     history_text.value = "история имен пуста"
    page.update()

  enter_button = ft.ElevatedButton(text="Ввести", on_click=button_click)
  text_input = ft.TextField(label="Введите текст", on_submit=button_click)
  delete_button = ft.ElevatedButton(text="Удалить", on_click=remove_last_name)
  page.add(greeting_text,ft.Row([text_input,enter_button,delete_button]),history_text)
ft.app(target=main)