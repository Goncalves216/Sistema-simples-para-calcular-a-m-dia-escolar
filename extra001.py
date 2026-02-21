def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            else:
                print('Nota deve estar entre 0 e 10.')
        except ValueError:
            print('Digite um número válido.')

def ler_inteiro_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor > 0:
                return valor
            else:
                print('Digite um número inteiro maior que zero.')
        except ValueError:
            print('Digite um número inteiro válido.')

def media(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)


def verificar_situacao(valor_media):
    if valor_media >= 7:
        return 'Aprovado'
    elif valor_media >= 5:
        return 'Recuperação'
    else:
        return 'Reprovado'


def sistema_de_media_escolar():
    ultima_media = None

    while True:
        print('\nSistema de média escolar')
        print('1. Calcular média')
        print('2. Verificar situação da última média')
        print('3. Sair')

        escolha = input('Escolha uma opção (1-3): ')

        if escolha == '1':
            quantidade = ler_inteiro_positivo('Quantas notas deseja inserir? ')
            notas = []

            for i in range(quantidade):
                nota = ler_nota(f'Digite a nota {i+1}: ')
                notas.append(nota)

            ultima_media = media(notas)
            print(f'Média: {ultima_media:.2f}')

        elif escolha == '2':
            if ultima_media is not None:
                print(f'Situação: {verificar_situacao(ultima_media)}')
            else:
                print('Nenhuma média calculada ainda.')

        elif escolha == '3':
            print('Encerrando...')
            break

        else:
            print('Escolha inválida!')


if __name__ == "__main__":
    sistema_de_media_escolar()
