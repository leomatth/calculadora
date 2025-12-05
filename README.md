# 🧮 Calculadora

Uma calculadora interativa com interface gráfica moderna, desenvolvida em Python com CustomTkinter.

## ✨ Características

- **Interface Moderna**: Design escuro com tema azul, desenvolvido com CustomTkinter
- **Operações Básicas**: Suporta adição, subtração, multiplicação e divisão
- **Botão Limpar**: Reset rápido da expressão com o botão "C"
- **Design Responsivo**: Botões com bordas arredondadas e layout limpo
- **Tratamento de Erros**: Mensagem de erro ao tentar operações inválidas

## 🛠️ Requisitos

- Python 3.7+
- CustomTkinter

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/calculadora.git
cd calculadora
```

2. Instale as dependências:
```bash
pip install customtkinter
```

## 🚀 Como Usar

Execute o script principal:
```bash
python calculadora.py
```

A janela da calculadora será aberta com uma interface intuitiva contendo:
- **Display**: Mostra a expressão sendo digitada
- **Botões numéricos**: De 0 a 9
- **Operadores**: `+`, `-`, `*`, `/`
- **Botão C**: Limpa a expressão
- **Botão =**: Calcula o resultado

## 📱 Interface

```
┌─────────────────────┐
│   Display           │
├─────────────────────┤
│ 7 | 8 | 9 | /      │
│ 4 | 5 | 6 | *      │
│ 1 | 2 | 3 | -      │
│ C | 0 | = | +      │
└─────────────────────┘
```

## 💻 Exemplo de Uso

1. Clique em `5`
2. Clique em `+`
3. Clique em `3`
4. Clique em `=`
5. Resultado: `8`

Para limpar, clique em `C`.

## ⚙️ Tecnologias Utilizadas

- **Python**: Linguagem de programação
- **CustomTkinter**: Framework para GUI moderna
- **Tkinter**: Backend para interface gráfica

## 📝 Estrutura do Código

A aplicação possui uma classe principal `Calculator` que herda de `ctk.CTk`:

- `__init__()`: Inicializa a interface e o display
- `_criar_botoes()`: Cria o layout dos botões
- `_botao_clicado()`: Gerencia cliques nos botões
- `_atualizar_display()`: Atualiza o display com a expressão
- `_calcular()`: Executa o cálculo e exibe o resultado

## 🐛 Tratamento de Erros

A calculadora exibe "Erro" quando:
- Operações inválidas são realizadas
- Expressões mal formatadas são processadas
- Divisão por zero é tentada

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se livre para:
1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abrir um Pull Request

## 📄 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo LICENSE para detalhes.

## ✍️ Autor

Desenvolvido com ❤️

---

**Divirta-se calculando!** 🎯