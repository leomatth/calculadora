import customtkinter as ctk



#logica de tudo, foi sofrido, use com carinho
class Calculator(ctk.CTk):

    def __init__(self):
        super().__init__()


        self.title("Calculadora")
        self.geometry("350x500")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.expressao = ""

        self.display = ctk.CTkEntry(
            self,
            width=320,
            height=80,
            corner_radius=12,
            font=("Arial", 30),
            justify="right"
        )
        self.display.pack(pady=20)

        self._criar_botoes()

    def _criar_botoes(self):

        botoes_layout = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        frame = ctk.CTkFrame(self)
        frame.pack()

        for linha in botoes_layout:
            linha_frame = ctk.CTkFrame(frame)
            linha_frame.pack(pady=5)

            for item in linha:
                btn = ctk.CTkButton(
                    linha_frame,
                    text=item,
                    width=60,
                    height=60,
                    corner_radius=12,
                    font=("Arial", 22),
                    command=lambda valor=item: self._botao_clicado(valor)
                )
                btn.pack(side="left", padx=5)

    def _botao_clicado(self, valor):

        if valor == "C":
            self.expressao = ""
            self._atualizar_display()
            return

        if valor == "=":
            self._calcular()
            return

        self.expressao += str(valor)
        self._atualizar_display()

    def _atualizar_display(self):
        self.display.delete(0, ctk.END)
        self.display.insert(0, self.expressao)

    def _calcular(self):
        try:
            resultado = str(eval(self.expressao))
            self.expressao = resultado
            self._atualizar_display()
        except:
            self.expressao = ""
            self.display.delete(0, ctk.END)
            self.display.insert(0, "Erro")





# rodar app
if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
