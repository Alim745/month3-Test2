import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT
    items_list = ft.Column()

    filter_type = "all"

    def create_item_row(item_name):
        checkbox = ft.Checkbox(label=item_name, value=False)

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            tooltip="Удалить",
            on_click=lambda e: (items_list.controls.remove(row), page.update())
        )

        row = ft.Row(
            controls=[checkbox, delete_button],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

        checkbox.on_change = lambda e: load_item()

        return row

    def add_item(_):
        if item_input.value.strip():
            items_list.controls.append(create_item_row(item_input.value.strip()))
            item_input.value = ""
            load_item()
            page.update()

    def load_item():
        for row in items_list.controls:
            checkbox = row.controls[0]
            if filter_type == "all":
                row.visible = True
            elif filter_type == "bought":
                row.visible = checkbox.value
            elif filter_type == "not_bought":
                row.visible = not checkbox.value
        page.update()

    item_input = ft.TextField(label="Введите товар", expand=True)

    filter_buttons = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Купленные", on_click=lambda e: set_filter("bought")),
        ft.ElevatedButton("Некупленные", on_click=lambda e: set_filter("not_bought")),
    ])

    def set_filter(f_type):
        nonlocal filter_type
        filter_type = f_type
        load_item()

    add_button = ft.ElevatedButton("Добавить", on_click=add_item)

    page.add(
        ft.Column([
            ft.Row([item_input, add_button]),
            filter_buttons,
            items_list
        ])
    )


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)