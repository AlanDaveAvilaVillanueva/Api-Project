# ======================================================
# FUNCIÓN PRINCIPAL
# ======================================================
from ui.frontend import App
from database.database import tablas_database

def main():
    tablas_database()  # crea las tablas si no existen
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()