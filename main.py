from models.database import BancoDeDados
from controllers.app_controller import AppController
from views.app_view import AppPrincipal

def iniciar_sistema():
    # 1. Instancia o Model (Banco de dados)
    db = BancoDeDados()
    
    # 2. Instancia o Controller injetando o Model
    controller = AppController(db)
    
    # 3. Instancia a View injetando o Controller
    app = AppPrincipal(controller)
    
    # 4. Inicia o loop da interface gráfica
    app.mainloop()

if __name__ == "__main__":
    iniciar_sistema()