# Tutorial de Configuração MIDI no Roland XPS-10

Este guia explica como configurar o teclado Roland XPS-10 para enviar dados MIDI corretamente via USB para o computador (Linux).

## Passo a Passo no Teclado

Para garantir que o Linux reconheça o teclado sem precisar de drivers proprietários (que não existem para Linux), devemos configurar o modo USB para **GENERIC**.

1. **Acesse o Menu:**
    * Pressione o botão **[MENU]**.

2. **Navegue até o Sistema:**
    * Use os botões de cursor (setas) para encontrar a opção **SYSTEM**.
    * Pressione **[ENTER]**.

3. **Encontre a Configuração USB:**
    * Use as setas para navegar até encontrar **USB DRIVER**.
    * *Nota:* Pode estar dentro de um submenu "MIDI" ou "USB", dependendo da versão do firmware.

4. **Altere para GENERIC:**
    * Se estiver como "VENDOR" (padrão de fábrica, que exige driver da Roland), mude para **GENERIC**.
    * **GENERIC:** Usa o driver padrão do sistema operacional (Class Compliant), ideal para Linux, iOS e Android.

5. **Salve e Reinicie:**
    * Pressione **[ENTER]** ou o botão de salvar (WRITE) se solicitado.
    * **Importante:** Desligue o teclado e ligue novamente para que a alteração tenha efeito.

## Verificação no Linux

Após reiniciar o teclado e conectá-lo via USB:

1. Abra o terminal.
2. Execute:

    ```bash
    aconnect -l
    ```

3. Você deve ver "Roland XPS-10" listado como um cliente MIDI.

---

## Dúvidas Comuns

* **Cabo:** Use um cabo de impressora (USB Tipo A para Tipo B).
* **Áudio via USB:** O XPS-10 **NÃO** transmite áudio via USB, apenas dados MIDI (notas). O áudio deve sair pelos cabos P10 (L/R) para a Focusrite, conforme o tutorial de conexões.
