from ui.menu import App as MenuApp
from ui.login import show_login


class App:
    """Arrancador de la aplicación.

    Muestra la pantalla de login (delegada en `ui.login`) y, si el
    login es exitoso, crea y ejecuta la `MenuApp`.
    """

    def __init__(self):
        self.menu_app = None

    def mainloop(self):
        # show_login devuelve el objeto usuario autenticado o None
        usuario = show_login()
        if not usuario:
            # Si no se autenticó, no arrancar la app principal
            return

        try:
            self.menu_app = MenuApp()
            self.menu_app.mainloop()
        except Exception as e:
            # Si ocurre un error al abrir la app principal, mostrarlo
            try:
                from utils.common import messagebox
                messagebox.showerror("Error", f"No se pudo iniciar la aplicación principal:\n{e}")
            except Exception:
                pass


__all__ = ["App"]
