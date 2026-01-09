# Fundamentos da Música e Tecnologia

Este projeto contém a documentação técnica e os scripts de automação para a produção de uma vídeo-aula demonstrativa sobre Fundamentos da Harmonia Tonal, integrando hardware (Roland XPS-10, Focusrite Scarlett 2i2) e software (Linux, JACK, VMPK, MuseScore, OBS) em tempo real.

## Estrutura do Projeto

* **`docs/`**: Documentação completa do processo.
  * `ficha_tecnica.md`: Detalhes da arquitetura de hardware e software utilizada.
  * `roteiro_video.md`: Script cronometrado para a gravação da aula.
  * `tutorial_conexoes.md`: Guia para conexão física dos equipamentos.
  * `tutorial_softwares.md`: Guia para configuração interna do VMPK e MuseScore.
  * `tutorial_obs.md`: Guia para configuração de cenas e gravação no OBS Studio.
* **`scripts/`**: Ferramentas de automação.
  * `setup_midi.sh`: Script Bash para conectar automaticamente as portas MIDI do teclado aos softwares.
* **`md/`**: Histórico de prompts e planejamento do projeto.

## Pré-requisitos

* Sistema Operacional: Linux (testado no Ubuntu 22.04 LTS).
* Hardware: Teclado MIDI/USB e Interface de Áudio.
* Software Instalado:
  * `qjackctl` (Servidor de Áudio JACK)
  * `vmpk` (Virtual MIDI Piano Keyboard)
  * `musescore3` (Editor de Partituras)
  * `obs-studio` (Gravação de Tela)
  * `aconnect` (Utilitário ALSA MIDI)

## Como Utilizar

1. **Conecte o Hardware** seguindo o `docs/tutorial_conexoes.md`.
2. **Inicie o Servidor de Áudio** (QjackCtl).
3. **Execute o Script de Automação** para abrir os programas e conectar o MIDI:

    ```bash
    ./scripts/setup_midi.sh
    ```

4. **Configure o OBS** seguindo o `docs/tutorial_obs.md`.
5. **Grave a Aula** seguindo o `docs/roteiro_video.md`.
