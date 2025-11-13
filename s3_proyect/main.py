from backend.db import crear_tabla_usuarios, crear_tabla_historial
from frontend.login_gui import crear_login

if __name__ == "__main__":
    print("🚀 Iniciando aplicación...")

    try:
        crear_tabla_usuarios()
        crear_tabla_historial()
        print("✅ Tablas verificadas o creadas correctamente.")
    except Exception as e:
        print(f"❌ Error al crear tablas: {e}")
        exit(1)

    # Iniciar interfaz de login
    try:
        crear_login()
    except Exception as e:
        print(f"❌ Error al iniciar la interfaz gráfica: {e}")
