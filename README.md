# Sistema de Notas de Alunos (CLI)

Um sistema simples de terminal para cadastrar alunos e suas notas, calcular a média da turma e descobrir quem teve a maior e a menor nota, além de permitir remover alunos pelo ID.

Projeto criado para treinar:

- Listas e dicionários em Python
- Funções separadas por responsabilidade
- Laços (while e for)
- Uso de max e min com key
- Estrutura de menu usando dicionário de funções
- Tratamento de erros e validação de entrada
- Organização de um pequeno “sistema real” no terminal

---

## 💻 Funcionalidades

O menu oferece as opções:

1. *Cadastrar aluno*  
   - Gera um id automático  
   - Pede o nome (ou usa "Aluno X" se ficar em branco)  
   - Pede a nota (aceita vírgula ou ponto)  
   - Só aceita valores entre 0 e 10

2. *Calcular média da turma*  
   - Calcula a média das notas de todos os alunos cadastrados

3. *Quantidade de alunos cadastrados*  
   - Mostra apenas o total de alunos na lista

4. *Mostrar todos os alunos registrados*  
   - Lista todos os alunos no formato:  
     ID: <id> - <nome> - nota <nota>

5. *Mostrar aluno com maior nota*  
   - Mostra o aluno com a maior nota, com nome, ID e nota formatada

6. *Mostrar aluno com menor nota*  
   - Mostra o aluno com a menor nota, com nome, ID e nota formatada

7. *Remover aluno por ID*  
   - Pede o ID do aluno  
   - Valida se o ID é numérico  
   - Procura na lista e remove o aluno, se existir

8. *Sair*  
   - Encerra o programa

---

## ▶ Como executar

No terminal, dentro da pasta do projeto:

```bash
python sistema_notas.py