# 🎛️ Logic Pro Pop Punk Chain Presets Library

Libreria completa e classificata di **Chain & Preset per Logic Pro** (macOS Apple Silicon M1+), progettata per **Alternative Rock, Pop Punk, Easycore ed Emo Punk** (*Blink-182, Finley, All Time Low, Neck Deep, A Day To Remember, Wel, NASKA*).

Tutti i preset utilizzano **esclusivamente i 24 plugin freeware già scaricati in `downloads/` + gli stock plugin nativi di Logic Pro** (policy 100% Freeware / Zero Trial: `ValhallaFutureVerb` demo è escluso).

---

## 📂 Mappa della Libreria (Categorie A–E)

| Cat. | Strumento / Obiettivo | Scheda Leggibile (Markdown) | Dati Strutturati (JSON) | Skill Antigravity Dedicata |
| :---: | :--- | :--- | :--- | :--- |
| **A** | **Voce Maschile Pop Punk (Clean)** *(3 varianti + Doubles/Gang Bus + 5 Aux Sends)* | [PRESETS_VOCAL_CLEAN.md](./A_vocal_male_poppunk/PRESETS_VOCAL_CLEAN.md) | [chains.json](./A_vocal_male_poppunk/chains.json) | `logic-chain-vocal-poppunk` |
| **B** | **Voce Maschile Pop Punk Sporca** *(Raspy, Raw Shout, Easycore Scream + Parallel Grit)* | [PRESETS_VOCAL_DIRTY.md](./B_vocal_male_dirty/PRESETS_VOCAL_DIRTY.md) | [chains.json](./B_vocal_male_dirty/chains.json) | `logic-chain-vocal-dirty` |
| **C** | **Chitarre Ritmiche Pop Punk** *(Classic Crunch, Modern Double, Easycore Quad + Bus + Fallback)* | [PRESETS_GUITAR_RHYTHM.md](./C_guitar_rhythm_poppunk/PRESETS_GUITAR_RHYTHM.md) | [chains.json](./C_guitar_rhythm_poppunk/chains.json) | `logic-chain-guitar-rhythm` |
| **D** | **Chitarre Lead Pop Punk** *(Octave Hook, Melodic Solo, Emo Clean Arpeggio + Sends + Fallback)* | [PRESETS_GUITAR_LEAD.md](./D_guitar_lead_poppunk/PRESETS_GUITAR_LEAD.md) | [chains.json](./D_guitar_lead_poppunk/chains.json) | `logic-chain-guitar-lead` |
| **E** | **Drum Pop Punk** *(Summing Stack Multi-Traccia completo 8 canali + Stereo Kit All-in-One)* | [PRESETS_DRUMS.md](./E_drums_poppunk/PRESETS_DRUMS.md) | [chains.json](./E_drums_poppunk/chains.json) | `logic-chain-drums` |

### Risorse Trasversali
- **Tassonomia, Controlli Verificati & Tabella BPM → ms**: [TAXONOMY_AND_SETTINGS_GUIDE.md](./TAXONOMY_AND_SETTINGS_GUIDE.md)
- **JSON Schema di Validazione**: [chain_preset.schema.json](./schema/chain_preset.schema.json)
- **Preset Open-Format Copy/Paste (`TDR Nova` XML)**: [open_format/IMPORT_GUIDE.md](./open_format/IMPORT_GUIDE.md)

---

## 💾 Come Salvare una Chain in Logic Pro su Mac (`.cst` e `.patch`)

I file nativi `.cst` (Channel Strip Setting) e `.patch` (Library Patch / Track Stack) di Logic Pro contengono lo stato binario dei plugin Audio Unit compilati per macOS. La procedura più rapida e sicura sul Mac è **costruire ogni chain una sola volta** seguendo le schede qui sopra e salvarla subito nella tua **User Library di Logic Pro**: da quel momento la richiami con **1 clic** in ogni progetto futuro!

### 1. Percorsi Ufficiali macOS della User Library di Logic Pro
Tutti i tuoi preset personali risiedono in `~/Music/Audio Music Apps/`:
- **Channel Strip Settings (`.cst` — singola traccia / singolo bus):**
  - Tracce Audio: `~/Music/Audio Music Apps/Channel Strip Settings/Track/`
  - Bus: `~/Music/Audio Music Apps/Channel Strip Settings/Bus/`
  - Aux: `~/Music/Audio Music Apps/Channel Strip Settings/Aux/`
- **Library Patches (`.patch` — consigliato! Salva singole tracce CON Aux Sends o interi Summing Track Stack):**
  - Audio / Audio Summing Stack: `~/Music/Audio Music Apps/Patches/Audio/`
  - Software Instrument / Drummer Summing Stack: `~/Music/Audio Music Apps/Patches/Instrument/`
  - Aux: `~/Music/Audio Music Apps/Patches/Aux/`

### 2. Procedura Rapida — Singola Chain come `.cst` (es. Voce Lead, Chitarra Ritmica L/R, Kick, Snare)
1. Crea una nuova traccia Audio in Logic Pro e inserisci gli slot nell'ordine esatto (`S1` → `S7`) dalla scheda Markdown.
2. Imposta i parametri `[FIXED]` e i valori di partenza `[TASTE]`; per i plugin **`TDR Nova`** puoi fare ancora più in fretta usando i blocchi XML copy-paste in [open_format/](./open_format/IMPORT_GUIDE.md) (`Preset Menu > Paste State`).
3. Nel Mixer (`X`), clicca il pulsante **`Setting`** in cima alla Channel Strip → **`Save Channel Strip Setting as...`**.
4. Organizza in sottocartelle pulite (es. `PopPunk/A_Vocals_Clean/A2_Modern_Punchy_Lead.cst`).

### 3. Procedura Consigliata — Intero Sistema con Bus & Sends come `.patch` (Track Stack!)
Perfetto per **Drum Multi-Traccia (E1)**, **Wall of Guitars + Rhythm Bus (C)** e **Lead Vocal + Aux Sends (A/B)**:
1. Seleziona tutte le tracce del gruppo (es. Kick, Snare, Toms, OH, Room + eventuali Aux instradati nello stack) → **`Track > Create Track Stack...` (`⇧⌘D`)** → scegli **`Summing Stack`** *(nota: i Folder Stack NON si possono salvare come `.patch`)*.
2. Inserisci la chain del Bus Master sulla traccia principale del Summing Stack e imposta tutti i Send/Aux interni.
3. Seleziona l'intestazione della traccia **Summing Stack Master**.
4. Apri la **Library (`Y`)** a sinistra → clicca **`Save...`** in basso a destra → salva come es. `PopPunk_E1_Drums_Modern_Stack.patch` dentro `Patches/Audio/PopPunk/` (o `Patches/Instrument/PopPunk/` se usi Producer Kit / SSD5).
5. In ogni nuovo brano ti basterà aprire la Library (`Y`) → **`User Patches > PopPunk`** e caricare l'intero Summing Stack con tutti i plugin e il routing già cablati!

---

## 🛠️ Validazione Automatica della Libreria

Per verificare in qualsiasi momento l'integrità dei JSON, l'assenza di plugin non scaricati o demo e la coerenza delle 5 Skill:
```powershell
.\.venv\Scripts\python scripts/validate_presets.py
.\.venv\Scripts\pytest -v
```
