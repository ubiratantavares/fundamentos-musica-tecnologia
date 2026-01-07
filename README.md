# Fundamentos da Música e Tecnologia

Este projeto tem como objetivo gerar materiais didáticos para uma aula sobre Fundamentos da Harmonia Tonal, com foco na Escala Maior e Tríades.

## Estrutura do Projeto

O projeto segue os princípios de OOP, SOLID, MVC e Clean Code.

- `src/model`: Definição das entidades musicais (Nota, Escala, Acorde).
- `src/view`: Geradores de arquivos (MusicXML e Slides).
- `src/controller`: Lógica de controle e orquestração.
- `main.py`: Ponto de entrada da aplicação.

## Pré-requisitos

- Python 3.8+
- MuseScore (para visualizar as partituras geradas)
- PowerPoint ou LibreOffice Impress (para visualizar os slides)

## Instalação

Instale as dependências listadas no arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Como Executar

Execute o arquivo principal:

```bash
python main.py
```

Os arquivos gerados estarão na pasta `output/`:

- `escala_do_maior.musicxml`
- `triades_do_maior.musicxml`
- `apresentacao_aula.pptx`
