def calculadora():
    print("Calculadora Simples")
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    while True:
        escolha = input("Digite o número da operação (1/2/3/4): ")

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Por favor, digite um número válido.")
                continue

            if escolha == '1':
                resultado = num1 + num2
                print(f"{num1} + {num2} = {resultado}")

            elif escolha == '2':
                resultado = num1 - num2
                print(f"{num1} - {num2} = {resultado}")

            elif escolha == '3':
                resultado = num1 * num2
                print(f"{num1} * {num2} = {resultado}")

            elif escolha == '4':
                if num2 == 0:
                    print("Erro: Divisão por zero não é permitida.")
                else:
                    resultado = num1 / num2
                    print(f"{num1} / {num2} = {resultado}")
            break
        else:
            print("Opção inválida. Por favor, escolha uma operação entre 1 e 4.")

if __name__ == "__main__":
    calculadora()
def calculadora():
    print("Calculadora Simples")
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    while True:
        escolha = input("Digite o número da operação (1/2/3/4): ")

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Por favor, digite um número válido.")
                continue

            if escolha == '1':
                resultado = num1 + num2
                print(f"{num1} + {num2} = {resultado}")

            elif escolha == '2':
                resultado = num1 - num2
                print(f"{num1} - {num2} = {resultado}")

            elif escolha == '3':
                resultado = num1 * num2
                print(f"{num1} * {num2} = {resultado}")

            elif escolha == '4':
                if num2 == 0:
                    print("Erro: Divisão por zero não é permitida.")
                else:
                    resultado = num1 / num2
                    print(f"{num1} / {num2} = {resultado}")
            break
        else:
            print("Opção inválida. Por favor, escolha uma operação entre 1 e 4.")

if __name__ == "__main__":
    calculadora()
def calculadora():
    print("Calculadora Simples")
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    while True:
        escolha = input("Digite o número da operação (1/2/3/4): ")

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Por favor, digite um número válido.")
                continue

            if escolha == '1':
                resultado = num1 + num2
                print(f"{num1} + {num2} = {resultado}")

            elif escolha == '2':
                resultado = num1 - num2
                print(f"{num1} - {num2} = {resultado}")
                
            elif escolha == '3':
                resultado = num1 * num2
                print(f"{num1} * {num2} = {resultado}")

            elif escolha == '4':
                if num2 == 0:
                    print("Erro: Divisão por zero não é permitida.")
                else:
                    resultado = num1 / num2
                    print(f"{num1} / {num2} = {resultado}")
            break
        else:
            print("Opção inválida. Por favor, escolha uma operação entre 1 e 4.")

if __name__ == "__main__":
    calculadora()
def calculadora():
    print("Calculadora Simples")
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    while True:
        escolha = input("Digite o número da operação (1/2/3/4): ")

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Por favor, digite um número válido.")
                continue

            if escolha == '1':
                resultado = num1 + num2
                print(f"{num1} + {num2} = {resultado}")

            elif escolha == '2':
                resultado = num1 - num2
                print(f"{num1} - {num2} = {resultado}")

            elif escolha == '3':
                resultado = num1 * num2
                print(f"{num1} * {num2} = {resultado}")

            elif escolha == '4':
                if num2 == 0:
                    print("Erro: Divisão por zero não é permitida.")
                else:
                    resultado = num1 / num2
                    print(f"{num1} / {num2} = {resultado}")
            break
        else:
            print("Opção inválida. Por favor, escolha uma operação entre 1 e 4.")

if __name__ == "__main__":
    calculadora()
echo "# teste" >> README.md
itinerário inicial
git adicionar README.md
git commit - m "primeiro commit"
git branch -M principal
git remote add origin https://github.com/GUSTA7x/teste.git
git push - u origem main
