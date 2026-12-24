# Sistema de Notas de Alunos — Python CLI

![Python](https://img.shields.io/badge/Python-7C3AED?style=flat-square&logo=python&logoColor=white)
![Projeto de estudo](https://img.shields.io/badge/Status-Projeto%20de%20estudo-312E53?style=flat-square)

Sistema de terminal para cadastrar alunos, registrar notas e consultar informações da turma. Projeto educacional para praticar funções, coleções e validações em Python.

## Funcionalidades

- Cadastro com ID automático e nome opcional.
- Validação de notas entre 0 e 10, aceitando vírgula ou ponto decimal.
- Cálculo de média e quantidade de alunos cadastrados.
- Listagem dos alunos.
- Consulta de maior e menor nota.
- Remoção por ID.

## Como executar

Requisitos: Python 3 e Git (caso prefira clonar o repositório). Não há dependências externas.

```bash
git clone https://github.com/gustvastone/sistema-notas-alunos-cli.git
cd sistema-notas-alunos-cli
python sistema_notas.py
```

No Windows, também é possível usar `py sistema_notas.py`.

## Menu

```text
[1] Cadastrar aluno
[2] Calcular media
[3] Quantidade de alunos cadastrados
[4] Mostrar todos os alunos registrados
[5] Mostrar aluno com maior nota
[6] Mostrar aluno com menor nota
[7] Remover aluno por ID
[8] Sair
```

Para experimentar, cadastre dois alunos com notas 8 e 10. A opção 2 exibe a média 9,00 (formatada como `9.00` no terminal).

## Conceitos praticados

- Listas e dicionários.
- Funções e responsabilidades separadas.
- Laços, validação e exceções.
- `sum`, `len`, `max` e `min` com `key`.
- Menu com dicionário de funções.

## Limitações e próximos passos

Os registros ficam em memória e não são salvos ao sair. Possíveis melhorias: persistência dos dados, suporte a várias notas por aluno e testes automatizados.

## Autor

Gustavo Rodrigues — [GitHub](https://github.com/gustvastone) · [HMR Lab](https://www.instagram.com/gustavohmr.lab/)
