# 🎸 PopPunk AU Studio Manager

![Platform](https://img.shields.io/badge/Platform-Windows%20%2B%20macOS%20M1-38bdf8?style=flat-square)
![Target DAW](https://img.shields.io/badge/Logic%20Pro-12%20%2F%2013%20(AU%20Apple%20Silicon)-22c55e?style=flat-square)
![License Policy](https://img.shields.io/badge/Plugins-100%25%20Freeware%20(Zero%20Trial)-f59e0b?style=flat-square)
![Backend](https://img.shields.io/badge/Backend-FastAPI%20%2B%20SSE-0ea5e9?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-44%20Passed%20(pytest)-22c55e?style=flat-square)

**Workstation Manager portabile e servizio in background** per raccogliere, verificare, scaricare e organizzare **plugin gratuiti permanenti in formato Audio Unit (`.component`) per Mac M1 / Logic Pro**, calibrati su **Alternative Rock, Pop Punk, Easycore ed Emo Punk** (riferimenti sonori: *All Time Low, Neck Deep, Wel, Finley, NASKA*).

> [!NOTE]
> **Cross-Platform Collector → Solo macOS AU**: Puoi montare ed eseguire l'app sia su **Windows** (per scaricare e preparare la libreria) sia su **macOS** (per scansionare Logic Pro e installare), ma gli installer gestiti sono **esclusivamente macOS Apple Silicon / Universal AU**.

---

## 🎯 Cosa fa in breve

- **3 Macro-Aree Complete** (28 plugin curati e recensiti, **zero trial a scadenza**):
  1. `01_Produzione` — Batterie rock/punk (*SSD5 Free, MT Power Drum Kit 2*), synth (*Surge XT, Vital*), sampler (*LABS, Decent Sampler*) e FX (*Kilohearts Essentials*).
  2. `02_Mixaggio` — EQ dinamici/analogici (*TDR Nova, SlickEQ*), compressori 1176/LA-2A/SSL Bus (*FETISH, LALA, BUSTERse, Kotelnikov, Molotok, MJUC jr.*), clipper (*Free Clip 2, KClip Zero*), saturazione (*CHOW Tape, IVGI*), vocal pitch/transient (*Graillon, Couture, OTT*), riverberi/delay (*Valhalla Supermassive, FreqEcho, Dragonfly*), limiter & metering (*LoudMax, SPAN, Youlean*).
  3. `03_AmpSim_Chitarra_Basso` — Amp modeling neurale e high-gain (*Neural Amp Modeler, IK TONEX CS, Amped Roots Free, Emissary + NadIR*), pedali (*BYOD*) e basso (*TSE BOD*).
- **Modalità Ibrida Trasparente**:
  - **Tier A (`direct` — 16 plugin)**: download automatico in streaming con barra di avanzamento live via **SSE** (`/api/events`).
  - **Tier B (`account` — 12 plugin)**: tracciamento in dashboard con link ufficiale, guida passo-passo e rilevamento automatico `.component` su Mac (senza mai aggirare login o CAPTCHA).
- **Playbook Interattivo Pop Punk / Easycore**: catene di segnale pronte per *Drums, Bass Split, Wall of Guitars, Vocals, Easycore Synths/FX, Mix Bus* collegate direttamente ai plugin del catalogo.
- **Radar Novità in Background**: controlla periodicamente feed RSS autorevoli (*Bedroom Producers Blog, Rekkerd*) e release GitHub verificate, scarta automaticamente trial/demo e mette i candidati nella coda **"Da Approvare"** (nessun download non approvato).

---

## 🏗️ Architettura

```mermaid
flowchart LR
    UI["Web Dashboard (http://127.0.0.1:8765)\n5 Tab · Progresso SSE · Playbook"] <-->|REST + SSE| API["FastAPI + APScheduler\n(Windows & macOS)"]
    API --> SEC["Security Gate\nWhitelist · Anti-Trial · Magic Bytes · SHA-256"]
    SEC --> DL["downloads/\n01_Produzione / 02_Mixaggio / 03_AmpSim\n+ manifest.json + GUIDA_INSTALLAZIONE_MAC.md"]
    API <--> MAC["macOS Logic Bridge (solo su Mac)\nScan .component + Firma Apple + Finder"]
```

---

## 🛡️ Policy di Sicurezza ("Bilanciata Pro")

| Controllo | Comportamento |
| :--- | :--- |
| **Zero Trial / Demo** | Filtro automatico su parole chiave (`trial`, `7-day`, `14-day`, `demo`, `limited time`, `intro price`) |
| **Whitelist Domini** | Consentiti solo domini ufficiali dei vendor (validati anche dopo eventuali redirect HTTP) |
| **GitHub Gate** | Bloccato di default; ammesse solo org audio verificate (`surge-synthesizer`, `sdatkinson`, `Chowdhury-DSP`, `michaelwillis`) con `>= 500` stelle e release stabili |
| **Magic Bytes & SHA-256** | Verifica binaria reale (`.dmg`, `.pkg`, `.zip`, `.tar.gz`; rifiuta HTML/`.exe`/`.msi`) + hash SHA-256 |
| **VirusTotal (Opzionale)** | Controllo hash SHA-256 via API v3 inserendo la propria API key gratuita nelle Impostazioni |
| **Firma Apple (su macOS)** | Verifica nativa con `pkgutil --check-signature`, `codesign` e `spctl` |

---

## 🚀 Avvio Rapido

### Su Windows (`Windows Collector`)
1. Assicurati di avere **Python 3.10+** nel `PATH`.
2. Fai doppio clic su `scripts\start.bat` (oppure esegui `.\scripts\start.bat` da PowerShell).
3. Lo script crea `.venv`, installa `requirements.txt`, avvia il servizio in background e apre **http://127.0.0.1:8765**.

### Su macOS (`Mac M1 + Logic Pro 12/13`)
```bash
git clone https://github.com/HunterSrc/poppunk-au-studio-manager.git
cd poppunk-au-studio-manager
chmod +x scripts/start.sh scripts/install_autostart_mac.sh
./scripts/start.sh
```
Su macOS si attiva automaticamente il **macOS Logic Assistant** che scansiona `/Library/Audio/Plug-Ins/Components/` e `~/Library/Audio/Plug-Ins/Components/` per rilevare i plugin già installati in Logic Pro.

### Avvio Automatico in Background (Opzionale)
- **Windows (Task Scheduler)**: `powershell -ExecutionPolicy Bypass -File scripts\install_autostart_win.ps1` *(aggiungi `-Uninstall` per rimuovere)*
- **macOS (LaunchAgent)**: `./scripts/install_autostart_mac.sh` *(aggiungi `--uninstall` per rimuovere)*

---

## 📦 Trasferimento Libreria Windows → Mac M1

1. Scarica i plugin su Windows nella cartella `downloads/` (organizzata per categoria).
2. Copia la cartella `downloads/` (o l'intero progetto) su SSD/chiavetta verso il Mac M1.
3. Apri `downloads/GUIDA_INSTALLAZIONE_MAC.md` sul Mac oppure avvia `./scripts/start.sh` per usare la dashboard con apertura guidata degli installer.

---

## 🧪 Test & Manutenzione

```powershell
# Suite completa (44 test: sicurezza, discovery RSS, API, downloader)
.\.venv\Scripts\pytest -v

# Controllo sintassi frontend
node --check frontend/app.js
```
