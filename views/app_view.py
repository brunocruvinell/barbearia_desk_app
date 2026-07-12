import tkinter as tk
from tkinter import messagebox, ttk

class AppPrincipal(tk.Tk):
    """
    A View apenas exibe componentes visuais e recolhe inputs do utilizador.
    Toda a ação lida com dados é enviada para o Controller.
    """
    def __init__(self, controller):
        super().__init__()
        self.controller = controller # Recebe o Controller via injeção de dependência
        
        self.title("Barbearia GB - MVC")
        self.geometry("600x720")
        self.configure(bg="#F5F3FF")
        
        self.style = ttk.Style()
        self.style.theme_use('clam') 
        self.style.configure("TRadiobutton", background="#FFFFFF", font=("Segoe UI", 11), padding=4)
        self.style.map("TRadiobutton", background=[('active', '#FFFFFF')])
        self.style.configure("TLabel", background="#FFFFFF")
        
        self.criar_menu_superior()
        self.criar_barra_navegacao()
        
        self.container = tk.Frame(self, bg="#F5F3FF")
        self.container.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        self.mostrar_home()

    def criar_menu_superior(self):
        barra_menu = tk.Menu(self)
        menu_sistema = tk.Menu(barra_menu, tearoff=0)
        menu_sistema.add_command(label="Sair", command=self.quit)
        barra_menu.add_cascade(label="Opções", menu=menu_sistema)
        self.config(menu=barra_menu)

    def criar_barra_navegacao(self):
        self.navbar = tk.Frame(self, bg="#4C1D95", pady=12)
        self.navbar.pack(fill=tk.X)
        
        btn_amarelo = {
            "font": ("Segoe UI", 10, "bold"), 
            "bg": "#FBBF24", "fg": "#4C1D95", 
            "activebackground": "#F59E0B", "activeforeground": "#4C1D95",
            "relief": "flat", "cursor": "hand2", "bd": 0, "padx": 15, "pady": 8
        }
        
        nav_center = tk.Frame(self.navbar, bg="#4C1D95")
        nav_center.pack(anchor="center")
        
        tk.Button(nav_center, text="👥 Clientes", command=self.mostrar_clientes, **btn_amarelo).pack(side=tk.LEFT, padx=10)
        tk.Button(nav_center, text="✂️ Barbeiros", command=self.mostrar_barbeiros, **btn_amarelo).pack(side=tk.LEFT, padx=10)
        tk.Button(nav_center, text="📅 Novo Agendamento", command=self.mostrar_agendamento, **btn_amarelo).pack(side=tk.LEFT, padx=10)

    def limpar_tela(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def criar_card_branco(self):
        card = tk.Frame(self.container, bg="#FFFFFF", padx=30, pady=30, highlightbackground="#DDD6FE", highlightthickness=1)
        card.pack(fill=tk.BOTH, expand=True)
        return card

    def mostrar_home(self):
        self.limpar_tela()
        card = self.criar_card_branco()
        tk.Label(card, text="Barbearia GB", font=("Segoe UI", 26, "bold"), bg="#FFFFFF", fg="#4C1D95").pack(pady=(40, 10))
        tk.Label(card, text="Controle de Agendamentos", font=("Segoe UI", 13), bg="#FFFFFF", fg="#6B7280").pack(pady=5)
        ttk.Separator(card, orient='horizontal').pack(fill='x', pady=25, padx=20)
        tk.Label(card, text="Utilize o menu superior para acessar as opções.", font=("Segoe UI", 11), bg="#FFFFFF", fg="#9CA3AF").pack()

    def mostrar_clientes(self):
        self.limpar_tela()
        card = self.criar_card_branco()
        tk.Label(card, text="Lista de Clientes", font=("Segoe UI", 16, "bold"), bg="#FFFFFF", fg="#4C1D95").pack(pady=(0, 15))
        
        lista = tk.Listbox(card, width=60, font=("Consolas", 10), bg="#F8FAFC", relief="flat", highlightbackground="#DDD6FE", highlightthickness=1)
        lista.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Pede os dados para o controller em vez de acessar o DB diretamente
        clientes = self.controller.listar_clientes()
        if not clientes:
            lista.insert(tk.END, " Nenhum cliente cadastrado ainda.")
        else:
            for nome, pontos in clientes:
                lista.insert(tk.END, f" Cliente: {nome.ljust(25)} | Pontos: {pontos}")

    def mostrar_barbeiros(self):
        self.limpar_tela()
        card = self.criar_card_branco()
        tk.Label(card, text="Equipe de Barbeiros", font=("Segoe UI", 16, "bold"), bg="#FFFFFF", fg="#4C1D95").pack(pady=(0, 15))
        
        lista = tk.Listbox(card, width=60, font=("Consolas", 10), bg="#F8FAFC", relief="flat", highlightbackground="#DDD6FE", highlightthickness=1)
        lista.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Pede os dados para o controller
        barbeiros = self.controller.listar_barbeiros()
        for b_id, nome, telefone in barbeiros:
            lista.insert(tk.END, f" ✂️ {nome.ljust(20)} | Contato: {telefone}")

    def mostrar_agendamento(self):
        self.limpar_tela()
        card = self.criar_card_branco()
        tk.Label(card, text="Novo Atendimento", font=("Segoe UI", 18, "bold"), bg="#FFFFFF", fg="#4C1D95").pack(pady=(0, 20))
        
        form_frame = tk.Frame(card, bg="#FFFFFF")
        form_frame.pack(fill=tk.X, padx=10)
        
        tk.Label(form_frame, text="Nome do Cliente:", font=("Segoe UI", 10, "bold"), bg="#FFFFFF", fg="#4B5563").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_cliente = ttk.Entry(form_frame, font=("Segoe UI", 11), width=37)
        self.entry_cliente.grid(row=1, column=0, sticky="w", pady=(0, 15))
        
        tk.Label(form_frame, text="Barbeiro Responsável:", font=("Segoe UI", 10, "bold"), bg="#FFFFFF", fg="#4B5563").grid(row=2, column=0, sticky="w", pady=5)
        
        # Pede lista de barbeiros pro controller
        barbeiros_db = self.controller.listar_barbeiros()
        nomes_barbeiros = [b[1] for b in barbeiros_db]
        
        self.combo_barbeiro = ttk.Combobox(form_frame, values=nomes_barbeiros, state="readonly", font=("Segoe UI", 11), width=35)
        if nomes_barbeiros: 
            self.combo_barbeiro.current(0)
        self.combo_barbeiro.grid(row=3, column=0, sticky="w", pady=(0, 20))
        
        options_frame = tk.Frame(card, bg="#FFFFFF")
        options_frame.pack(fill=tk.X, padx=10, pady=10)
        
        col1 = tk.Frame(options_frame, bg="#FFFFFF")
        col1.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        col2 = tk.Frame(options_frame, bg="#FFFFFF")
        col2.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        tk.Label(col1, text="Serviço Escolhido:", font=("Segoe UI", 10, "bold"), bg="#FFFFFF", fg="#4B5563").pack(anchor="w", pady=(0, 5))
        self.var_servico = tk.StringVar(value="corte")
        ttk.Radiobutton(col1, text="Corte + Navalha (R$ 50)", variable=self.var_servico, value="corte").pack(anchor="w", pady=4)
        ttk.Radiobutton(col1, text="Barba + Toalha (R$ 45)", variable=self.var_servico, value="barba").pack(anchor="w", pady=4)
        
        tk.Label(col2, text="Forma de Pagamento:", font=("Segoe UI", 10, "bold"), bg="#FFFFFF", fg="#4B5563").pack(anchor="w", pady=(0, 5))
        self.var_pagamento = tk.StringVar(value="pix")
        ttk.Radiobutton(col2, text="PIX (5% Desconto)", variable=self.var_pagamento, value="pix").pack(anchor="w", pady=4)
        ttk.Radiobutton(col2, text="Cartão (Normal)", variable=self.var_pagamento, value="cartao").pack(anchor="w", pady=4)
        
        btn_finalizar = tk.Button(
            card, text="FINALIZAR ATENDIMENTO", font=("Segoe UI", 12, "bold"), 
            bg="#FBBF24", fg="#4C1D95", activebackground="#F59E0B", activeforeground="#4C1D95",
            relief="flat", cursor="hand2", pady=12, command=self.solicitar_processamento
        )
        btn_finalizar.pack(fill=tk.X, pady=(30, 20))
        
        self.txt_recibo = tk.Text(card, height=7, font=("Consolas", 10), bg="#F8FAFC", fg="#1F2937", relief="flat", highlightbackground="#DDD6FE", highlightthickness=1)
        self.txt_recibo.pack(fill=tk.X)

    def solicitar_processamento(self):
        """Coleta as informações visuais e envia para o Controller processar"""
        nome_cliente = self.entry_cliente.get().strip()
        if not nome_cliente:
            messagebox.showwarning("Aviso", "Por favor, digite o nome do cliente!")
            return
            
        idx_barbeiro = self.combo_barbeiro.current()
        if idx_barbeiro == -1:
            messagebox.showwarning("Aviso", "Selecione um barbeiro!")
            return
            
        tipo_servico = self.var_servico.get()
        tipo_pagamento = self.var_pagamento.get()
        
        # Envia os dados para o Controller tentar processar e salvar
        try:
            recibo = self.controller.processar_agendamento(
                nome_cliente, idx_barbeiro, tipo_servico, tipo_pagamento
            )
            # Exibe o recibo retornado pelo Controller
            self.txt_recibo.delete(1.0, tk.END)
            self.txt_recibo.insert(tk.END, recibo)
            
        except Exception as e:
            messagebox.showerror("Erro no Processamento", str(e))