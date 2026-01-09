# Tutorial de Configuração Interna dos Softwares (VMPK e MuseScore)

Este guia garante que o VMPK e o MuseScore estejam configurados corretamente para receber os sinais MIDI que o script de automação enviará. Estas configurações geralmente precisam ser feitas apenas uma vez.

## 1. Configurando o VMPK (Virtual MIDI Piano Keyboard)

1. Abra o **VMPK**.
2. No menu superior, clique em **Editar** > **Conexões MIDI**.
3. Na janela que abrir, verifique as seguintes opções:
    * **Driver MIDI:** Selecione `ALSA` (padrão no Linux) ou `JACK` (se estiver usando o QjackCtl). O script funciona melhor com `ALSA` pois o `aconnect` opera nessa camada.
    * **Conexões de Entrada:**
        * Marque a caixa **"Ativar Entrada MIDI"**.
        * No menu suspenso "Porta de Entrada", você pode deixar em branco ou selecionar "Roland XPS-10" se aparecer. Mesmo que deixe em branco, o script forçará a conexão externamente, o importante é a caixa "Ativar" estar marcada.
    * **Conexões de Saída:**
        * Se quiser ouvir o som gerado pelo computador (não recomendado se já usa o som do Roland), ative a saída. Para este projeto, recomendamos **desmarcar** "Ativar Saída MIDI" ou deixar o volume do VMPK no zero, para evitar som duplicado com o Roland.
4. Clique em **OK**.
5. **Teste:** Toque uma tecla no Roland. Se a tecla correspondente no VMPK "afundar" (ficar cinza/azul), está funcionando.

## 2. Configurando o MuseScore 3

1. Abra o **MuseScore 3**.
2. No menu superior, clique em **Editar** > **Preferências**.
3. Vá para a aba **E/S** (Entrada/Saída).
4. Na seção **Entrada MIDI (MIDI Input)**:
    * Verifique se o driver está selecionado (geralmente `ALSA` ou `JACK`).
    * Se houver uma lista de dispositivos, certifique-se de que o seu teclado ou "Porta 0" esteja selecionado.
5. Clique em **OK** para fechar as preferências.
6. **Passo Crítico (Ativação na Barra de Ferramentas):**
    * Olhe para a barra de ferramentas no topo da tela (onde tem os botões de Play, notas, etc.).
    * Localize o ícone de um **Plugue MIDI** (um círculo com 5 pontinhos em arco). O nome do botão é "Alternar Entrada MIDI".
    * Certifique-se de que este botão esteja **ATIVADO** (pressionado/escuro). Se estiver desativado, o MuseScore ignorará o teclado mesmo com tudo conectado.
7. **Teste:**
    * Crie uma nova partitura ou abra uma existente.
    * Selecione um compasso ou pausa.
    * Pressione a tecla **N** no teclado do computador para entrar no **Modo de Inserção de Notas**.
    * Toque uma nota no Roland. A nota deve aparecer escrita na pauta imediatamente.

---

## Resumo de Verificação

* **VMPK:** Caixa "Ativar Entrada MIDI" marcada? (Sim)
* **MuseScore:** Botão "Alternar Entrada MIDI" na barra superior ativado? (Sim)
* **MuseScore:** Modo de inserção de notas (tecla N) ativo? (Sim)

Se esses três pontos estiverem corretos, o script `setup_midi.sh` fará a mágica da conexão acontecer.
