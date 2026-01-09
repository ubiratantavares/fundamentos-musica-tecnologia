# Tutorial de Configuração do OBS Studio para Gravação Musical

Este guia orienta a configuração do OBS Studio para gravar a vídeo-aula integrando VMPK, MuseScore, Webcam e Áudio da Focusrite.

## 1. Configuração Inicial (Settings)

Abra o OBS Studio e vá em **Configurações (Settings)**.

### A. Vídeo

* **Resolução de Base (Canvas):** 1920x1080 (Full HD) ou 1280x720 (HD).
* **Resolução de Saída (Output):** 1280x720 (Recomendado para o edital, arquivo mais leve).
* **FPS:** 30.

### B. Saída (Output)

* **Modo de Saída:** Simples.
* **Taxa de Bits de Vídeo (Video Bitrate):** 2500 Kbps a 4000 Kbps.
* **Caminho de Gravação:** Escolha uma pasta de fácil acesso.
* **Formato de Gravação:** `mkv` (mais seguro contra falhas) ou `mp4` (mais compatível). *Se gravar em mkv, depois use Arquivo > Converter Gravações para virar mp4.*

### C. Áudio

* **Taxa de Amostragem:** 44.1 kHz (deve ser igual à do JACK/Focusrite).
* **Canais:** Estéreo.
* **Dispositivos de Áudio Globais:** Desative todos (coloque em "Disabled"). Vamos adicionar apenas o necessário na cena para evitar ruídos.

---

## 2. Criação da Cena Híbrida

No painel **Cenas (Scenes)**, crie uma nova cena chamada "Aula Musica".

No painel **Fontes (Sources)**, adicione os seguintes elementos na ordem (de baixo para cima):

### 1. Captura do MuseScore (Fundo/Principal)

1. Clique no **+** > **Captura de Janela (Window Capture)**.
2. Nomeie como "MuseScore".
3. Em "Janela", selecione `mscore` ou `MuseScore`.
4. Ajuste o tamanho para ocupar a maior parte da tela, deixando espaço nas laterais ou rodapé se necessário.

### 2. Captura do VMPK (Teclado Virtual)

1. Clique no **+** > **Captura de Janela (Window Capture)**.
2. Nomeie como "VMPK".
3. Em "Janela", selecione `vmpk`.
4. Posicione o teclado virtual na parte inferior da tela ou em uma lateral livre.
5. *Dica:* Segure `ALT` e arraste as bordas da fonte para cortar (crop) partes desnecessárias da janela do VMPK (como menus), deixando só as teclas.

### 3. Webcam (Professor)

1. Clique no **+** > **Dispositivo de Captura de Vídeo (Video Capture Device)**.
2. Nomeie como "Webcam".
3. Selecione sua webcam.
4. Redimensione e posicione em um canto (geralmente inferior direito) onde não cubra a pauta musical nem o teclado virtual.

### 4. Áudio da Focusrite (Som do Teclado + Voz)

Aqui há duas opções, dependendo de como você usa o microfone:

**Opção A: Microfone e Teclado entram na Focusrite (Entrada 1 e 2)**

1. Clique no **+** > **Captura de Entrada de Áudio (Audio Input Capture)**.
2. Nomeie como "Focusrite".
3. Selecione a interface `Scarlett 2i2` (ou o dispositivo JACK se estiver usando o plugin jack-sink, mas direto via ALSA/Pulse costuma funcionar se o JACK não estiver bloqueando exclusivamente).
    * *Nota:* Se o OBS não detectar o som com o JACK rodando, instale o `obs-studio-plugin-jack` e use a fonte "JACK Input Client".

**Opção B: Apenas Teclado na Focusrite, Voz em outro Microfone USB**

1. Adicione "Captura de Entrada de Áudio" -> Focusrite (para o teclado).
2. Adicione "Captura de Entrada de Áudio" -> Seu Microfone USB (para a voz).

---

## 3. Mixagem de Áudio (Audio Mixer)

No painel **Misturador de Áudio (Audio Mixer)**:

1. Toque o teclado forte. A barra da Focusrite deve bater no amarelo (-15dB a -6dB). Não deixe bater no vermelho (0dB).
2. Fale no microfone. Ajuste o volume para ficar equilibrado com o teclado.
3. **Dica de Ouro:** Se o som do teclado estiver saindo só de um lado (ex: só esquerda), clique na engrenagem ao lado da fonte de áudio > **Propriedades de Áudio Avançadas** e marque a caixa **Mono**. Isso centraliza o som.

---

## 4. Teste Final

1. Clique em **Iniciar Gravação**.
2. Fale e toque algo.
3. Pare a gravação.
4. Assista ao vídeo gerado. Verifique:
    * Se o som está limpo.
    * Se o VMPK e MuseScore estão sincronizados com o som.
    * Se sua voz está audível sobre o instrumento.

Se tudo estiver ok, você está pronto para gravar a aula!
