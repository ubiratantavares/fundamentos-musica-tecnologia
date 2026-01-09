# Tutorial de Conexão de Hardware e Áudio

Este guia descreve passo a passo como conectar fisicamente o teclado Roland XPS-10, a interface de áudio Focusrite Scarlett 2i2 e o computador para preparar o ambiente de produção.

## 1. Conexões Físicas (Hardware)

### A. Conexão de Áudio (Som do Teclado)

O objetivo é levar o som de alta qualidade do Roland XPS-10 para dentro do computador através da interface Focusrite.

1. **Cabos Necessários:** Você precisará de **dois cabos P10 (TS) Mono**.
2. **No Roland XPS-10:**
    * Localize as saídas de áudio na parte traseira, geralmente marcadas como **OUTPUT L/MONO** e **R**.
    * Conecte um cabo na saída **L/MONO**.
    * Conecte o outro cabo na saída **R**.
3. **Na Focusrite Scarlett 2i2:**
    * Conecte a outra ponta do cabo que vem do **L/MONO** na **Entrada 1** (Input 1) da interface.
    * Conecte a outra ponta do cabo que vem do **R** na **Entrada 2** (Input 2) da interface.
    * **Ajuste de Ganho:**
        * Toque o teclado com volume médio/alto.
        * Gire os botões de ganho (Gain) ao redor das entradas 1 e 2 até que a luz fique verde ao tocar. Se ficar vermelha, diminua o ganho para evitar distorção.
        * Certifique-se de que a chave "Inst/Line" (se houver) esteja configurada para **Line** (ou desligada de Inst), pois o teclado é um sinal de linha.

### B. Conexão de Dados (MIDI)

O objetivo é enviar os dados das notas tocadas para o computador para controlar o VMPK e o MuseScore.

1. **Cabo Necessário:** Um cabo **USB Tipo A para Tipo B** (cabo de impressora comum) ou o cabo específico do teclado.
2. **No Roland XPS-10:** Conecte a ponta quadrada (Tipo B) na porta **USB COMPUTER** na traseira do teclado.
3. **No Computador:** Conecte a ponta retangular (Tipo A) em uma porta USB livre do seu notebook/PC.

### C. Conexão da Interface ao Computador

1. **Cabo Necessário:** Cabo USB (geralmente USB-C ou Tipo B, dependendo da geração da Scarlett) que acompanha a interface.
2. **Conexão:** Conecte a Focusrite Scarlett 2i2 ao computador via USB.

## 2. Verificação no Sistema (Linux Ubuntu)

Após realizar as conexões físicas:

1. **Ligue os equipamentos:** Ligue o teclado Roland XPS-10. A Focusrite é alimentada via USB e deve acender os LEDs.
2. **Abra o Terminal** e execute os comandos de verificação:

    * **Verificar Áudio (Focusrite):**

        ```bash
        cat /proc/asound/cards
        ```

        *Procure por "Scarlett 2i2" ou "USB-Audio" na lista.*

    * **Verificar MIDI (Roland):**

        ```bash
        aconnect -l
        ```

        *Procure por "Roland XPS-10" na lista de clientes.*

## 3. Configuração do Servidor de Áudio (QjackCtl)

Para garantir baixa latência e roteamento correto:

1. Abra o **QjackCtl**.
2. Clique em **Setup** (Configurações).
3. Na aba **Settings** (Configurações):
    * **Driver:** Selecione `alsa`.
    * **Interface:** Selecione a sua `Focusrite Scarlett 2i2` (pode aparecer como `hw:USB` ou similar).
    * **Sample Rate:** `44100` ou `48000`.
    * **Frames/Period:** `128` (menor latência, exige mais da CPU).
    * **Buffer Size:** `2` (menor latência, exige mais da CPU).
4. Clique em **OK** e depois em **Start** na tela principal do QjackCtl.

Agora seu sistema está pronto para rodar o script de automação (`scripts/setup_midi.sh`) e iniciar a gravação.
