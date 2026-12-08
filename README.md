# PopPunk AU Studio Manager

Gestore portatile e dashboard web per raccogliere, verificare e organizzare plugin **Audio Unit (AU Apple Silicon)** per **Logic Pro 12/13** su **Mac M1**, con playbook dedicato a **Pop Punk, Alternative Rock, Easycore ed Emo Punk** (riferimenti sonori: *All Time Low, Neck Deep, Wel, Finley, NASKA*).

---

## Funzionalità Principali

- **Modalità Dual-OS Automatica**:
  - **Windows Collector**: scarica e verifica in sicurezza i pacchetti macOS (`.dmg`, `.pkg`, `.zip`) su PC Windows, pronti per essere trasferiti su Mac.
  - **macOS Logic Assistant**: su Mac M1 abilita la scansione diretta dei componenti `.component` in `/Library/Audio/Plug-Ins/Components/` e `~/Library/Audio/Plug-Ins/Components/`.
- **Tier A (Auto-Download) & Tier B (Account/Manager)**:
  - **Tier A**: download diretto da fonti ufficiali o GitHub Releases con barra di avanzamento live via **SSE (Server-Sent Events)**.
  - **Tier B**: link rapido al sito ufficiale / manager proprietario per plugin che richiedono account.
- **Playbook Pop Punk / Easycore**:
  - Catene di segnale interattive per *Drums, Bass Split, Wall of Guitars, Vocals, Easycore Synths/FX, Mix Bus* con accesso diretto alla guida di ogni plugin.
- **Radar Novità Freeware**:
  - Monitoraggio periodico di RSS audio e GitHub Releases per scoprire nuovi plugin AU compatibili Apple Silicon, con approvazione manuale prima del download.

---

## Garanzie di Sicurezza

1. **Solo fonti ufficiali**: download esclusivamente tramite HTTPS da domini verificati o repository GitHub ufficiali.
2. **Verifica SHA-256**: ogni file scaricato viene controllato tramite impronta crittografica SHA-256.
3. **VirusTotal (opzionale)**: se configuri una API Key nelle impostazioni, i file vengono verificati anche tramite VirusTotal.
4. **Verifica Firma Apple (su macOS)**: controllo integrità e firma notarizzata su Mac.

---

## Avvio Rapido

### Su Windows (Collector)
1. Assicurati di avere **Python 3.10+** installato e aggiunto al `PATH`.
2. Fai doppio clic su `scripts\start.bat` (oppure eseguilo da terminale).
3. Lo script crea automaticamente `.venv`, installa le dipendenze e apre `http://127.0.0.1:8765`.

### Su macOS (Mac M1 + Logic Pro)
1. Apri il Terminale nella cartella del progetto e rendi eseguibili gli script:
   ```bash
   chmod +x scripts/start.sh scripts/install_autostart_mac.sh
   ```
2. Avvia la dashboard:
   ```bash
   ./scripts/start.sh
   ```
3. Il server parte in background (log in `data/server.log`) e apre automaticamente `http://127.0.0.1:8765`.

---

## Portabilità Windows → Mac M1

Puoi usare Windows per scaricare tutta la libreria e poi spostarla su Mac senza riscaricare nulla:

1. Su Windows, clicca **Scarica Tutti i Verificati** nella barra superiore.
2. Vai nel tab **Impostazioni & Portabilità** e clicca **Esporta Guida Offline Mac**.
3. Copia l'intera cartella del progetto (incluse `downloads/` e `data/studio.db`) su SSD esterno o cloud verso il tuo Mac M1.
4. Su Mac, avvia `./scripts/start.sh`: l'app rileverà macOS e mostrerà il pulsante **Scansiona AU Logic**.
5. Apri gli installer dalla dashboard (**Apri Cartella / Installer**) e, al termine, premi **Scansiona AU Logic** per aggiornare lo stato dei plugin installati.

---

## Avvio Automatico (Autostart)

### Windows (Task Scheduler senza finestra console)
```powershell
# Installa autostart all'accesso
powershell -ExecutionPolicy Bypass -File scripts\install_autostart_win.ps1

# Rimuovi autostart
powershell -ExecutionPolicy Bypass -File scripts\install_autostart_win.ps1 -Uninstall
```

### macOS (LaunchAgent)
```bash
# Installa LaunchAgent
./scripts/install_autostart_mac.sh

# Rimuovi LaunchAgent
./scripts/install_autostart_mac.sh --uninstall
```
