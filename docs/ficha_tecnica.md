# Ficha Técnica do Projeto

## Identificação

**Título do Projeto:** Fundamentos da Música em Ambiente Tecnológico: Escala Maior e Tríades no Teclado
**Autor:** [Nome do Candidato]
**Eixo Temático:** Eixo 2 – Música e Tecnologia
**Linha de Pesquisa:** Criação de produtos tecnomusicais

## Arquitetura do Sistema (Pipeline Final Validado)

O projeto utiliza uma arquitetura híbrida de hardware e software, rodando sobre Linux Ubuntu, garantindo baixa latência e integração multimídia em tempo real.

### Hardware

1. **Instrumento Controlador:** Teclado Sintetizador Roland XPS-10 (Conexão USB-MIDI e Áudio L/R).
2. **Interface de Áudio:** Focusrite Scarlett 2i2 (Captura de áudio de alta fidelidade).
3. **Computador:** Notebook processando áudio, MIDI e vídeo simultaneamente.

### Software

1. **Sistema Operacional:** Linux Ubuntu 22.04.5 LTS.
2. **Servidor de Áudio/MIDI:** JACK Audio Connection Kit (gerenciado via qjackctl).
3. **Visualização:** VMPK (Virtual MIDI Piano Keyboard) - para feedback visual do gesto.
4. **Notação:** MuseScore 3 - para transcrição em tempo real.
5. **Captura e Transmissão:** OBS Studio 30.2.3.
6. **Automação e Scripts:** Python 3 (biblioteca music21) e Bash.

## Fluxo de Dados (Data Flow)

### 1. Fluxo MIDI (Controle e Visualização)

O sinal MIDI é gerado pelo **Roland XPS-10** via USB e gerenciado pelo servidor **JACK/ALSA**, que distribui o sinal simultaneamente para:

* **VMPK:** Exibe as teclas pressionadas em tempo real (feedback visual).
* **MuseScore 3:** Escreve as notas na pauta em tempo real (feedback notacional).

```mermaid
graph LR
    Roland[Roland XPS-10] -- MIDI USB --> Linux[Linux Kernel/ALSA]
    Linux -- aconnect --> VMPK
    Linux -- aconnect --> MuseScore
```

### 2. Fluxo de Áudio (Sonoridade)

O áudio é gerado internamente pelo **Roland XPS-10** para garantir a qualidade timbrística original.

* Saída de Linha (L/R) do Roland -> Entrada da **Focusrite Scarlett 2i2**.
* Focusrite Scarlett 2i2 -> **OBS Studio** (via ALSA/JACK).

### 3. Fluxo de Vídeo (Composição Final)

O **OBS Studio** compõe a cena final integrando:

* Captura de Janela: VMPK.
* Captura de Janela: MuseScore / Slides.
* Captura de Vídeo: Webcam (Candidato).
* Captura de Áudio: Interface Focusrite.

## Configurações Específicas

* **JACK:** Sample Rate 44100 Hz, Buffer 256 frames (baixa latência).
* **Vídeo:** 1280x720 (HD), 30 FPS, formato MP4.
