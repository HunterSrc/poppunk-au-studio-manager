# 🎸 PopPunk AU Studio Manager

![Platform](https://img.shields.io/badge/Platform-Windows%20%2B%20macOS%20M1-38bdf8?style=flat-square)
![Target DAW](https://img.shields.io/badge/Logic%20Pro-12%20%2F%2013%20(AU%20Apple%20Silicon)-22c55e?style=flat-square)
![License Policy](https://img.shields.io/badge/Plugins-100%25%20Freeware%20(Zero%20Trial)-f59e0b?style=flat-square)
![Backend](https://img.shields.io/badge/Backend-FastAPI%20%2B%20SSE-0ea5e9?style=flat-square)
![Logic Presets](https://img.shields.io/badge/Logic%20Presets-A--E%20%2B%205%20Skills-a855f7?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-51%20Passed%20(pytest)-22c55e?style=flat-square)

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
- **Libreria Preset Logic Pro (A–E) + 5 Skill Dedicate**: preset classificati su 4 assi (JSON + Markdown + 12 XML copy-paste `TDR Nova`) e 5 Skill Antigravity per generare chain su misura tarate su BPM, microfono, accordatura e stile.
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
2. Copia la cartella `downloads/` insieme a `presets/` (o clona/aggiorna l'intero repository Git) verso il Mac M1.
3. Apri `downloads/GUIDA_INSTALLAZIONE_MAC.md` sul Mac oppure avvia `./scripts/start.sh` per usare la dashboard con apertura guidata degli installer.
4. Segui [presets/README.md](./presets/README.md) per ricreare e salvare una sola volta le chain come `.cst` / `.patch` (Summing Track Stack) dentro `~/Music/Audio Music Apps/`.

---

## 🎛️ Libreria Preset Logic Pro (Categorie A–E) & 5 Skill On-Demand

Oltre al download e alla gestione dei plugin AU, il repository include una libreria completa e versionata di **Chain & Preset per Logic Pro** in [`presets/`](./presets/README.md), progettata rigorosamente sui **24 plugin freeware scaricati + Stock Logic Pro** (policy 100% Zero-Trial).

| Cat. | Strumento | Scheda & JSON | Skill Dedicata (`.agents/skills/`) |
| :---: | :--- | :--- | :--- |
| **A** | **Voce Maschile Pop Punk (Clean)** *(3 varianti + Doubles/Gang + 5 Aux)* | [Markdown](./presets/A_vocal_male_poppunk/PRESETS_VOCAL_CLEAN.md) · [JSON](./presets/A_vocal_male_poppunk/chains.json) | `logic-chain-vocal-poppunk` |
| **B** | **Voce Maschile Pop Punk Sporca** *(Raspy, Raw Shout, Easycore Scream + Parallel Grit)* | [Markdown](./presets/B_vocal_male_dirty/PRESETS_VOCAL_DIRTY.md) · [JSON](./presets/B_vocal_male_dirty/chains.json) | `logic-chain-vocal-dirty` |
| **C** | **Chitarre Ritmiche Pop Punk** *(Crunch, Double Tight, Quad Wall + Bus + Fallback)* | [Markdown](./presets/C_guitar_rhythm_poppunk/PRESETS_GUITAR_RHYTHM.md) · [JSON](./presets/C_guitar_rhythm_poppunk/chains.json) | `logic-chain-guitar-rhythm` |
| **D** | **Chitarre Lead & Clean Pop Punk** *(Octaves, Solo, Emo Clean Arpeggio + Sends)* | [Markdown](./presets/D_guitar_lead_poppunk/PRESETS_GUITAR_LEAD.md) · [JSON](./presets/D_guitar_lead_poppunk/chains.json) | `logic-chain-guitar-lead` |
| **E** | **Drum Pop Punk** *(Summing Stack Multi-Traccia + Stereo Kit All-in-One)* | [Markdown](./presets/E_drums_poppunk/PRESETS_DRUMS.md) · [JSON](./presets/E_drums_poppunk/chains.json) | `logic-chain-drums` |

### Risorse & Open-Format
- **Tassonomia Multi-Asse (`S0–S7`, `FIXED / SOURCE_DEPENDENT / TASTE`) & Tabella BPM→ms**: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](./presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- **12 Preset XML Copy-Paste per `TDR Nova`**: [presets/open_format/IMPORT_GUIDE.md](./presets/open_format/IMPORT_GUIDE.md) *(incolla direttamente in TDR Nova via `Paste State` su Mac)*
- **Schema di Validazione**: [presets/schema/chain_preset.schema.json](./presets/schema/chain_preset.schema.json)

### Come Usare le 5 Skill per Preset Su Misura
Quando lavori con l'agente in questo workspace, puoi chiedere un preset adattato al tuo brano indicando **sottogenere/band, BPM, sorgente/microfono e difetti della traccia**: la skill calcolerà automaticamente tutti i tempi in ms dal BPM e restituirà gli slot ordinati `S0→S7` + blocco XML `TDR Nova`.
- *Esempio Voce Sporca:* `"Dammi una chain Logic per voce maschile sporca stile Neck Deep a 180 BPM registrata con SM7B un po' nasale"`
- *Esempio Chitarre:* `"Prepara una chain chitarre ritmiche quad-track Easycore in Drop C a 175 BPM con fallback senza file NAM"`
- *Esempio Batteria:* `"Genera un Summing Stack batteria Pop Punk a 185 BPM con rullante che buca il muro di chitarre"`

### ⚠️ Accorgimenti Tecnici Importanti (Logic Pro su Mac M1)
- **Zero-Trial / Demo**: eventuali installer demo (es. `ValhallaFutureVerbOSXDemo`) vanno esclusi dalle chain per mantenere la libreria 100% permanente.
- **Circuiti Reali di Logic `Compressor`**: imposta sempre **`Auto Gain = Off`**. Usa **`Vintage VCA`** per lo SSL G-Bus (Drum Bus a `30 ms` attack), **`Studio VCA`** per Focusrite Red 3 (pulito/vocal bus/toms), **`Studio FET`** per 1176, **`Vintage Opto`** per LA-2A e **`Platinum Digital`** per il sidechain ducking sugli Aux.
- **Limiti Free Edition & Utility Incluse**: su `Auburn Graillon 2` usa solo Pitch Correction/Shifter (no `PTM`/`Bitcrusher`); su `Auburn Couture` usa solo il motore transienti (no `Saturation`); su `Panagement 2` usa `Pan`/`Far`/`Width` (no Binaural Delay). Ricorda inoltre che **`Kilohearts Essentials` include gratuitamente `kHs Clipper`**, ideale per il peak shaving su rullante e Drum Bus.
- **Dragonfly Reverb AU su macOS**: se l'installer GitHub v3.2.10 non include il `.component` AU sul tuo Mac, usa la build AU gratuita di PluginGuru oppure sostituisci 1:1 con **`TAL-Reverb-4`** (plate) / **`Logic Tape Delay`** (slap/room), già indicati come fallback in ogni preset.
- **Salvataggio Nativo `.cst` / `.patch`**: i file binari di Logic vanno salvati una sola volta sul Mac (`Setting > Save Channel Strip Setting as...` per `.cst`; **Library `Y` > `Save...`** su un **Summing Track Stack** per salvare l'intera batteria/chitarre/voci con Bus e Aux in un unico `.patch`).

---

## 🧪 Test & Manutenzione

```powershell
# Validazione dedicata libreria preset (A-E), 12 XML TDR Nova e 5 Skill
.\.venv\Scripts\python scripts/validate_presets.py

# Suite completa (51 test: sicurezza, discovery RSS, API, downloader, preset & skill)
.\.venv\Scripts\pytest -v

# Controllo sintassi frontend
node --check frontend/app.js
```
