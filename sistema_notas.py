#Criação dos dados globais

list_alunos = []
proximo_id = 1

#Função que vai mostar os menus. 
def mostrar_menu():
    print('[1] Cadastrar aluno')
    print('[2] Calcular media')
    print('[3] Quantidade de alunos cadastrados')
    print('[4] Mostrar todos os alunos registrados')
    print('[5] Mostrar aluno com maior nota')
    print('[6] Mostrar aluno com menor nota')
    print('[7] Remover aluno por ID')
    print('[8] Sair')

#Função que solicita a nota do aluno. Com simples tratamento  de erro. 
def solicitar_nota():
    while True:
        entrada = input('Digite a nota do aluno: ').strip()
        try:
            nota = float(entrada.replace(',', '.'))
        except ValueError:
            print('Valor invalido. Digite a nota usando numeros.')
            continue
        if 0 <= nota <= 10:
            return nota
        print('A nota deve estar entre 0 e 10.')

# Função da opção [1] 
def cadastrar_aluno():
    global proximo_id # Global porque vai mecher no codigo diretamente.
    nome = input('Digite o nome do aluno: ').strip() or f'Aluno {proximo_id}'
    nota = solicitar_nota()
    list_alunos.append({'id': proximo_id, 'nome': nome, 'nota': nota})
    proximo_id += 1
    print(f'Aluno {nome} cadastrado com sucesso.')

# Função da opção [2]
def calcular_media():
    if not list_alunos:
        print('Nenhum aluno cadastrado para calcular media.')
        return
    media = sum(aluno['nota'] for aluno in list_alunos) / len(list_alunos)
    print(f'Media das notas: {media:.2f}')

#Função da opção [3] contar (apenas contar) quantos alunos tem na lista.
def quantidade_alunos():
    print(f'Total de alunos cadastrados: {len(list_alunos)}')

#Função da opção [4] mostra todos alunos registrado (id/nome/nota).
def mostrar_todos():
    if not list_alunos:
        print('Nenhum aluno cadastrado.')
        return
    for aluno in list_alunos:
        print(f"ID {aluno['id']}: {aluno['nome']} - nota {aluno['nota']:.2f}")

#Função da opção [5] mostra aluno com a melhor nota (nota/nome/id).
def aluno_com_melhor_nota():
    if not list_alunos:
        print('Nenhum aluno cadastrado.')
        return
    aluno = max(list_alunos, key=lambda a: a['nota'])
    print(f"Maior nota: {aluno['nota']:.2f} - {aluno['nome']} (ID {aluno['id']})")

#Função da opção [6] mostra o aluno com a pior nota (nota/nome/id).
def aluno_com_pior_nota():
    if not list_alunos:
        print('Nenhum aluno cadastrado.')
        return
    aluno = min(list_alunos, key=lambda a: a['nota'])
    print(f"Menor nota: {aluno['nota']:.2f} - {aluno['nome']} (ID {aluno['id']})")

#Função [7] remover aluno por id.
def remover_aluno_por_id():
    if not list_alunos:
        print('Nenhum aluno cadastrado.')
        return
    entrada = input('Digite o ID do aluno que deseja remover: ').strip()
    if not entrada.isdigit():
        print('ID invalido. Use apenas numeros inteiros.')
        return
    alvo_id = int(entrada)
    for idx, aluno in enumerate(list_alunos):
        if aluno['id'] == alvo_id:
            del list_alunos[idx]
            print(f"Aluno ID {alvo_id} removido com sucesso.")
            return
    print(f"Nenhum aluno encontrado com o ID {alvo_id}.")

#Função que vai mostrar o menu de opções.
funcoes_menu = {
    '1': cadastrar_aluno,
    '2': calcular_media,
    '3': quantidade_alunos,
    '4': mostrar_todos,
    '5': aluno_com_melhor_nota,
    '6': aluno_com_pior_nota,
    '7': remover_aluno_por_id,
}


if __name__ == '__main__':
    while True:
        mostrar_menu()
        opcao = input('Escolha uma opcao: ').strip()
        if opcao == '8':
            print('Encerrando o programa.')
            break
        funcao = funcoes_menu.get(opcao)
        if funcao:
            funcao()
        else:
            print('Opcao invalida. Tente novamente.')