import datetime
import flet as ft
import uuid  # Importa o uuid

# ========== CLASSES DE NEGÓCIO ==========

class Pessoa:
    """Classe base para pessoas do sistema."""
    def __init__(self, nome, telefone, email):
        self.__nome = nome
        self.__telefone = telefone
        self.__email = email

    def get_nome(self):
        return self.__nome

    def get_telefone(self):
        return self.__telefone

    def get_email(self):
        return self.__email

    def set_telefone(self, telefone):
        self.__telefone = telefone

    def set_email(self, email):
        self.__email = email

    def exibir_informacoes(self):
        return f"Nome: {self.__nome}, Telefone: {self.__telefone}, Email: {self.__email}"

class Cliente(Pessoa):
    """Cliente herda de Pessoa e possui um ID único."""
    def __init__(self, nome, telefone, email):
        super().__init__(nome, telefone, email)
        self.__id = str(uuid.uuid4())[:8]

    def get_id(self):
        return self.__id

    def exibir_informacoes(self):
        return f"ID: {self.__id}, " + super().exibir_informacoes()

class Quarto:
    """Classe que representa um quarto do hotel."""
    def __init__(self, numero, tipo, preco, imagem):
        self.__numero = numero
        self.__tipo = tipo
        self.__preco_diaria = preco
        self.__disponivel = True
        self.__imagem = imagem

    def get_numero(self):
        return self.__numero

    def get_tipo(self):
        return self.__tipo

    def get_preco_diaria(self):
        return self.__preco_diaria

    def esta_disponivel(self):
        return self.__disponivel

    def set_disponibilidade(self, status):
        self.__disponivel = status

    def get_imagem(self):
        return self.__imagem

class Reserva:
    """Classe que representa uma reserva."""
    def __init__(self, cliente, quarto, checkin, checkout):
        self.cliente = cliente
        self.quarto = quarto
        self.checkin = checkin
        self.checkout = checkout
        self.status = "Ativa"

class GerenciadorDeReservas:
    """Gerencia clientes, quartos e reservas."""
    def __init__(self):
        self.clientes = []
        self.quartos = []
        self.reservas = []

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def encontrar_cliente_por_email(self, email):
        for c in self.clientes:
            if c.get_email() == email:
                return c
        return None

    def adicionar_quarto(self, quarto):
        self.quartos.append(quarto)

    def criar_reserva(self, cliente, quarto, checkin, checkout):
        if quarto.esta_disponivel():
            reserva = Reserva(cliente, quarto, checkin, checkout)
            self.reservas.append(reserva)
            quarto.set_disponibilidade(False)
            return reserva
        return None

    def cancelar_reserva(self, reserva):
        reserva.status = "Cancelada"
        reserva.quarto.set_disponibilidade(True)

    def listar_reservas(self):
        return self.reservas

    def listar_clientes(self):
        return self.clientes

    def listar_quartos_disponiveis(self):
        return [q for q in self.quartos if q.esta_disponivel()]

# ========== INTERFACE COM FLET ==========

def main(page: ft.Page):
    # Configurações iniciais da página
    page.title = "Refúgio dos Sonhos - Sistema de Reservas"
    page.theme_mode = ft.ThemeMode.DARK  # Mude para tema escuro
    page.scroll = True

    app = GerenciadorDeReservas()

    # Imagens dos quartos e header
    imagens = [
        "https://www.triptofollow.com/wp-content/uploads/2020/12/IMG_0608.jpg",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTyZqWj-b3Ld36dQuZnivKt-nb2qbLa_2u8zV_cX_eks1-m2fRqf2YQvoje7_H3yDivoVk&usqp=CAU",
        "https://i.pinimg.com/1200x/40/d9/f3/40d9f3b29ee1ec6e2a6145294b9a308f.jpg"
    ]
    header_imagem = "https://i.pinimg.com/1200x/a5/a5/82/a5a582c2415d7788188c0b45936af384.jpg"

    # Campos do formulário
    nome_field = ft.TextField(label="Nome", bgcolor="#2C2C2C", color="white")
    telefone_field = ft.TextField(label="Telefone", bgcolor="#2C2C2C", color="white")
    email_field = ft.TextField(label="Email", bgcolor="#2C2C2C", color="white")
    quarto_dropdown = ft.Dropdown(label="Quarto", options=[
        ft.dropdown.Option("101"),
        ft.dropdown.Option("102"),
        ft.dropdown.Option("201")
    ])
    checkin_field = ft.TextField(label="Check-in (dd/mm/yyyy)", bgcolor="#2C2C2C", color="white")
    checkout_field = ft.TextField(label="Check-out (dd/mm/yyyy)", bgcolor="#2C2C2C", color="white")

    def criar_header():
        """Cria o cabeçalho da aplicação com navegação."""
        return ft.Container(
            content=ft.Column([
                ft.Container(
                    content=ft.Image(
                        src=header_imagem,
                        fit=ft.ImageFit.CONTAIN,
                        height=300,  # Ajuste o tamanho da imagem aqui
                        width=float('inf'),
                        expand=True
                    ),
                    border=ft.Border(
                        top=ft.BorderSide(color="blue", width=2),
                        right=ft.BorderSide(color="blue", width=2),
                        bottom=ft.BorderSide(color="blue", width=2),
                        left=ft.BorderSide(color="blue", width=2),
                    ),  # Adiciona bordas azuis
                    padding=5  # Adiciona um pouco de padding interno
                ),
                ft.Text("Refúgio dos Sonhos", size=29, weight="bold", text_align=ft.TextAlign.CENTER, color="white"),
                ft.Divider(color="white"),
                ft.Row([
                    ft.TextButton("Início", on_click=lambda _: atualizar_home()),
                    ft.TextButton("Nova Reserva", on_click=formulario_reserva),
                    ft.TextButton("Ver Reservas", on_click=ver_reservas),
                    ft.TextButton("Clientes", on_click=ver_clientes)
                ], alignment=ft.MainAxisAlignment.CENTER)
            ], spacing=10),
            padding=ft.padding.all(10),
            bgcolor="#1E1E1E"  # Cor de fundo do cabeçalho
        )

    # Adiciona quartos iniciais
    app.adicionar_quarto(Quarto(101, "single", 180.0, imagens[0]))
    app.adicionar_quarto(Quarto(102, "double", 250.0, imagens[1]))
    app.adicionar_quarto(Quarto(201, "suite", 400.0, imagens[2]))

    def formulario_reserva(e=None, quarto_selecionado=None):
        """Exibe o formulário para criar uma nova reserva."""

        def reservar_click(ev):
            # Coleta e valida os dados do formulário
            nome = nome_field.value.strip()
            telefone = telefone_field.value.strip()
            email = email_field.value.strip()
            quarto_num = quarto_dropdown.value
            checkin = checkin_field.value.strip()
            checkout = checkout_field.value.strip()

            # Validação básica
            if not (nome and telefone and email and quarto_num and checkin and checkout):
                page.snack_bar = ft.SnackBar(ft.Text("Preencha todos os campos!", color="red"))
                page.snack_bar.open = True
                page.update()
                return

            try:
                checkin_dt = datetime.datetime.strptime(checkin, "%d/%m/%Y")
                checkout_dt = datetime.datetime.strptime(checkout, "%d/%m/%Y")
                if checkout_dt <= checkin_dt:
                    raise ValueError("Check-out deve ser após check-in.")
            except ValueError as ve:
                page.snack_bar = ft.SnackBar(ft.Text(str(ve), color="red"))
                page.snack_bar.open = True
                page.update()
                return

            # Busca ou cria cliente
            cliente_existente = app.encontrar_cliente_por_email(email)
            cliente = cliente_existente if cliente_existente else Cliente(nome, telefone, email)
            if not cliente_existente:
                app.adicionar_cliente(cliente)

            # Busca o quarto selecionado
            quarto_obj = next(q for q in app.quartos if str(q.get_numero()) == quarto_num)

            if not quarto_obj.esta_disponivel():
                page.snack_bar = ft.SnackBar(ft.Text("Quarto já reservado!", color="red"))
                page.snack_bar.open = True
                page.update()
                return

            # Cria a reserva
            reserva = app.criar_reserva(cliente, quarto_obj, checkin, checkout)

            if reserva:
                page.snack_bar = ft.SnackBar(ft.Text("Reserva criada com sucesso!", color="green"))
                page.snack_bar.open = True
                atualizar_home()  # Volta para tela inicial e atualiza disponibilidade
            else:
                page.snack_bar = ft.SnackBar(ft.Text("Erro: Quarto indisponível!", color="red"))
                page.snack_bar.open = True

            page.update()

        page.controls.clear()
        page.controls.append(criar_header())
        page.controls.append(
            ft.Column([
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Text("Formulário de Reserva", size=25, weight="bold", text_align=ft.TextAlign.CENTER, color="white"),
                            nome_field,
                            telefone_field,
                            email_field,
                            quarto_dropdown,
                            checkin_field,
                            checkout_field,
                            ft.ElevatedButton("Reservar", on_click=reservar_click, width=300),
                            ft.TextButton("← Voltar", on_click=lambda _: atualizar_home(), color="white")
                        ], alignment=ft.MainAxisAlignment.CENTER, spacing=15),
                        padding=30,
                        width=350,
                        bgcolor="#2C2C2C"  # Cor de fundo do card
                    ),
                    elevation=6,
                    shape=ft.RoundedRectangleBorder(radius=15)
                )
            ], alignment=ft.MainAxisAlignment.CENTER, expand=True)
        )
        page.update()

    def atualizar_home():
        page.controls.clear()
        lista_quartos = []

        for quarto in app.quartos:
            cor = "#DFF5FF" if quarto.esta_disponivel() else "#FFCCCC"
            status = "Disponível" if quarto.esta_disponivel() else "Indisponível"

            def ir_para_reserva(e, quarto=quarto):
                formulario_reserva(e, quarto_selecionado=quarto)

            card = ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Image(src=quarto.get_imagem(), height=150, fit=ft.ImageFit.COVER),
                        ft.Text(f"Quarto {quarto.get_numero()} - {quarto.get_tipo().capitalize()}", size=16, weight="bold", color="white"),
                        ft.Text(f"Preço: R$ {quarto.get_preco_diaria():.2f}", color="white"),
                        ft.Text(f"Status: {status}", color="white"),
                        ft.ElevatedButton("Reservar", on_click=ir_para_reserva, disabled=not quarto.esta_disponivel())
                    ]),
                    bgcolor=cor,
                    padding=15,
                    border_radius=10,
                ),
                elevation=4,
                width=280
            )
            lista_quartos.append(card)

        page.controls.append(
            ft.Column([
                criar_header(),
                ft.ResponsiveRow(
                    controls=[
                        ft.Container(content=q, col={"sm": 12, "md": 6, "xl": 4})
                        for q in lista_quartos
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                    run_spacing=20,
                )
            ], spacing=20)
        )
        page.update()

    def ver_reservas(e):
        page.controls.clear()
        cards = []

        for r in app.reservas:
            cor = "#E0F7FA" if r.status == "Ativa" else "#ECEFF1"
            status_color = "#2E7D32" if r.status == "Ativa" else "#9E9E9E"

            def cancelar(ev, reserva=r):
                app.cancelar_reserva(reserva)
                ver_reservas(None)

            card = ft.Card(
                elevation=3,
                content=ft.Container(
                    bgcolor=cor,
                    padding=15,
                    border_radius=10,
                    content=ft.Column([
                        ft.Text(f"Cliente: {r.cliente.get_nome()}", size=16, weight="bold", color="white"),
                        ft.Text(f"Quarto: {r.quarto.get_numero()} - {r.quarto.get_tipo().capitalize()}", color="white"),
                        ft.Text(f"Período: {r.checkin} a {r.checkout}", color="white"),
                        ft.Text(f"Status: {r.status}", color=status_color, weight="bold"),
                        ft.Row([
                            ft.ElevatedButton(
                                "Cancelar",
                                icon=ft.Icons.CANCEL,
                                on_click=cancelar,
                                disabled=r.status == "Cancelada"
                            )
                        ], alignment=ft.MainAxisAlignment.END)
                    ])
                )
            )
            cards.append(ft.Container(content=card, col={"sm": 12, "md": 6, "xl": 4}))

        page.controls.append(
            ft.Column([
                criar_header(),
                ft.Text("Reservas Atuais", size=25, weight="bold", color="white"),
                ft.ResponsiveRow(controls=cards, spacing=10, run_spacing=10),
                ft.TextButton("← Voltar", on_click=lambda _: atualizar_home(), color="white")
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )
        page.update()

    def ver_clientes(e):
        page.controls.clear()
        cards = []

        for c in app.clientes:
            card = ft.Card(
                elevation=2,
                content=ft.Container(
                    bgcolor="#2C2C2C",  # Cor de fundo do card
                    padding=15,
                    border_radius=10,
                    content=ft.Column([
                        ft.Text(f"ID: {c.get_id()}", size=12, weight="bold", color="white"),
                        ft.Text(f"Nome: {c.get_nome()}", size=16, weight="bold", color="white"),
                        ft.Text(f"Telefone: {c.get_telefone()}", color="white"),
                        ft.Text(f"E-mail: {c.get_email()}", color="white")
                    ])
                )
            )
            cards.append(ft.Container(content=card, col={"sm": 12, "md": 6, "xl": 4}))

        page.controls.append(
            ft.Column([
                criar_header(),
                ft.Text("Clientes Cadastrados", size=25, weight="bold", color="white"),
                ft.ResponsiveRow(controls=cards, spacing=10, run_spacing=10),
                ft.TextButton("← Voltar", on_click=lambda _: atualizar_home(), color="white")
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )
        page.update()

    atualizar_home()

ft.app(target=main)