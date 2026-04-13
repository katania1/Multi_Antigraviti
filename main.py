import flet as ft
from config_manager import load_profiles, get_active_config, set_active_profile, add_profile

def main(page: ft.Page):
    page.title = "Менеджер Профилей"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 400
    page.window_height = 600

    current_name, current_admin, current_url = get_active_config()

    welcome_text = ft.Text(f"Привет, {current_admin}!", size=24, weight="bold", color=ft.Colors.BLUE_300)
    url_text = ft.Text(f"Сервер: {current_url}", size=16, color=ft.Colors.GREY_400)
    
    def open_settings(e=None):
        data = load_profiles()
        
        def on_profile_select(e, selected_name):
            set_active_profile(selected_name)
            nonlocal current_name, current_admin, current_url
            current_name, current_admin, current_url = get_active_config()
            
            # Обновляем текст на экране
            welcome_text.value = f"Привет, {current_admin}!"
            url_text.value = f"Сервер: {current_url}"
            page.appbar.title.value = f"Активен: {current_name}"
            
            page.dialog.open = False
            page.update()

        # --- ПОЛЯ ДЛЯ ДОБАВЛЕНИЯ НОВОГО ПРОФИЛЯ ---
        tf_name = ft.TextField(label="Имя профиля (напр. Work)", width=300)
        tf_admin = ft.TextField(label="Имя пользователя", width=300)
        tf_url = ft.TextField(label="URL (http://...)", width=300)

        def save_new_profile(e):
            if tf_name.value and tf_admin.value and tf_url.value:
                add_profile(tf_name.value, tf_admin.value, tf_url.value)
                page.dialog.open = False
                page.update()
                open_settings() # Переоткрываем окно, чтобы увидеть новый профиль

        # Создаем список кнопок для существующих профилей
        profile_buttons = []
        for p in data["profiles"]:
            btn = ft.ElevatedButton(
                f"{p['name']} ({p['admin']})", 
                bgcolor=ft.Colors.GREEN_700 if p['name'] == current_name else ft.Colors.BLUE_GREY_800,
                color=ft.Colors.WHITE,
                width=300,
                on_click=lambda e, name=p["name"]: on_profile_select(e, name)
            )
            profile_buttons.append(btn)

        settings_dlg = ft.AlertDialog(
            title=ft.Text("Управление профилями"),
            content=ft.Column([
                ft.Text("Сохраненные профили:", weight="bold"),
                ft.Column(profile_buttons, spacing=5),
                ft.Divider(height=20, color=ft.Colors.BLUE_GREY_700),
                ft.Text("Добавить новый:", weight="bold"),
                tf_name, tf_admin, tf_url,
                ft.ElevatedButton("Сохранить профиль", on_click=save_new_profile, bgcolor=ft.Colors.BLUE_700, color=ft.Colors.WHITE) 
            ], tight=True, scroll=ft.ScrollMode.AUTO)
        )
        page.dialog = settings_dlg
        settings_dlg.open = True
        page.update()

    page.appbar = ft.AppBar(
        title=ft.Text(f"Активен: {current_name}"),
        center_title=False,
        bgcolor=ft.Colors.BLUE_GREY_900,
        actions=[
            ft.IconButton(ft.Icons.MANAGE_ACCOUNTS, on_click=open_settings, tooltip="Сменить профиль")
        ]
    )

    page.add(
        ft.Column([welcome_text, url_text], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

ft.app(target=main)
