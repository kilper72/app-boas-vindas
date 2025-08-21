from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label


class MeuApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        titulo = Label(
            text="App de Boas-Vindas",
            font_size=28,
            bold=True,
            size_hint=(1, 0.2),
            halign="center",
            valign="middle"
        )
        titulo.bind(size=titulo.setter("text_size"))
        layout.add_widget(titulo)

        self.text_input_nome = TextInput(
            hint_text="Digite seu nome",
            multiline=False,
            size_hint=(1, 0.2)
        )
        layout.add_widget(self.text_input_nome)

        self.text_input_idade = TextInput(
            hint_text="Digite sua idade",
            multiline=False,
            input_filter="int", 
            size_hint=(1, 0.2)
        )
        layout.add_widget(self.text_input_idade)

        self.label = Label(
            text="",
            font_size=20,
            size_hint=(1, 0.3),
            halign="center",
            valign="middle"
        )
        self.label.bind(size=self.label.setter("text_size"))
        layout.add_widget(self.label)

    
        botao = Button(
            text="Enviar",
            size_hint=(1, 0.2),
            background_normal="",
            background_color=(0.2, 0.6, 0.9, 1),
            color=(1, 1, 1, 1),
            font_size=22
        )
        botao.bind(on_press=self.enviar)
        layout.add_widget(botao)

        return layout

    def enviar(self, instance):
        nome = self.text_input_nome.text.strip()
        idade_texto = self.text_input_idade.text.strip()

        if not nome:
            self.label.text = "Por favor, digite seu nome."
            return

        if not idade_texto.isdigit():
            self.label.text = "Por favor, digite uma idade válida."
            return

        idade = int(idade_texto)
        if idade >= 18:
            self.label.text = f"Bem-vindo(a), {nome}! Você é maior de idade."
        else:
            self.label.text = f"Bem-vindo(a), {nome}! Você é menor de idade."
        if idade >= 60:
            self.label.text = f"Bem-vindo(a), ! Olá, {nome}! Você é idoso e merece muito respeito ❤️"
        


if __name__ == "__main__":
    MeuApp().run()
