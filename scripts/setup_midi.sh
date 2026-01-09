#!/bin/bash

# Script de Configuração Automática do Ambiente de Produção Musical
# Conecta Roland XPS-10 ao VMPK e MuseScore (Suporte Híbrido ALSA/JACK)

echo "=== Iniciando Configuração do Ambiente Musical ==="

# 1. Verificar se o JACK está rodando
if ! pgrep -x "jackd" > /dev/null; then
    echo "AVISO: Servidor JACK não parece estar rodando."
    echo "Recomendação: Inicie o qjackctl e clique em 'Start' antes de rodar este script."
    echo "Pressione ENTER para continuar mesmo assim ou CTRL+C para cancelar."
    read
fi

# 2. Iniciar a2jmidid (Ponte ALSA -> JACK)
# Isso é essencial se o MuseScore estiver usando JACK MIDI
if ! pgrep -x "a2jmidid" > /dev/null; then
    echo "Iniciando a2jmidid (Ponte ALSA-JACK)..."
    a2jmidid -e &
    sleep 2
else
    echo "a2jmidid já está rodando."
fi

# 3. Iniciar Aplicações
echo "--- Verificando aplicações ---"

if ! pgrep -x "vmpk" > /dev/null; then
    echo "Iniciando VMPK..."
    vmpk &
    sleep 3
else
    echo "VMPK já está rodando."
fi

if ! pgrep -f "mscore" > /dev/null && ! pgrep -f "musescore" > /dev/null; then
    echo "Iniciando MuseScore 3..."
    musescore3 & 
    sleep 10
else
    echo "MuseScore já está rodando."
fi

echo "Aguardando estabilização dos clientes..."
sleep 2

# 4. Estratégia de Conexão (Tenta ALSA primeiro, depois JACK)
echo "--- Realizando Conexões ---"

# --- ALSA (aconnect) ---
# Usado para VMPK (se estiver em ALSA) e MuseScore (se estiver em ALSA)

get_alsa_id() {
    aconnect -l | grep -i "$1" | head -n 1 | awk '{print $2}' | tr -d ':'
}

ROLAND_ALSA=$(get_alsa_id "XPS-10")
VMPK_ALSA=$(get_alsa_id "VMPK")
if [ -z "$VMPK_ALSA" ]; then VMPK_ALSA=$(get_alsa_id "MIDI In"); fi
MUSESCORE_ALSA=$(get_alsa_id "MuseScore")

if [ -n "$ROLAND_ALSA" ]; then
    echo "Teclado detectado no ALSA (ID: $ROLAND_ALSA)"
    
    # Tenta conectar VMPK via ALSA
    if [ -n "$VMPK_ALSA" ]; then
        echo "Conectando VMPK via ALSA..."
        aconnect $ROLAND_ALSA:0 $VMPK_ALSA:0 2>/dev/null && echo "✔ VMPK Conectado (ALSA)"
    fi

    # Tenta conectar MuseScore via ALSA
    if [ -n "$MUSESCORE_ALSA" ]; then
        echo "Tentando conectar MuseScore via ALSA..."
        aconnect $ROLAND_ALSA:0 $MUSESCORE_ALSA:0 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "✔ MuseScore Conectado (ALSA)"
        else
            echo "⚠️ Falha via ALSA. MuseScore deve estar usando JACK MIDI."
        fi
    fi
else
    echo "⚠️ Teclado não detectado no ALSA. Verifique USB."
fi

# --- JACK (jack_connect) ---
# Usado se o MuseScore estiver configurado para JACK MIDI

echo "--- Tentando Conexões via JACK ---"

# Lista portas JACK para debug
# jack_lsp

# Nome da porta do Roland no JACK (via a2jmidid)
# Geralmente é "a2j:XPS-10 [20] (capture): XPS-10 MIDI 1"
ROLAND_JACK=$(jack_lsp | grep "a2j.*XPS-10.*capture")

# Nome da porta do MuseScore no JACK
# Geralmente "mscore:midi_in_1" ou similar
MUSESCORE_JACK=$(jack_lsp | grep "mscore.*in")

if [ -n "$ROLAND_JACK" ] && [ -n "$MUSESCORE_JACK" ]; then
    echo "Conectando via JACK: $ROLAND_JACK -> $MUSESCORE_JACK"
    jack_connect "$ROLAND_JACK" "$MUSESCORE_JACK"
    if [ $? -eq 0 ]; then
        echo "✔ MuseScore Conectado (JACK)"
    else
        echo "❌ Falha na conexão JACK."
    fi
else
    if [ -z "$ROLAND_JACK" ]; then echo "ℹ️ Porta JACK do Roland não encontrada (a2jmidid rodando?)."; fi
    if [ -z "$MUSESCORE_JACK" ]; then echo "ℹ️ Porta JACK do MuseScore não encontrada."; fi
fi

echo "=== Configuração Concluída ==="
echo "Verifique as conexões no QjackCtl > Graph/Connect."
