---
name: logic-chain-vocal-poppunk
description: >-
  Use this skill whenever the user asks for a Logic Pro preset, signal chain,
  or mixing settings for Clean Male Pop Punk / Alternative Rock / Emo Punk
  vocals (lead, doubles, harmonies, or gang vocals; e.g., Blink-182, Finley,
  All Time Low, Neck Deep, NASKA, Wel) using the workspace's 24 downloaded
  freeware AU plugins plus Logic Pro Stock plugins.
---

# Logic Pro Chain Generator — Voce Maschile Pop Punk Clean (Cat. A)

Genera su richiesta un preset completo, classificato e pronto da copiare in **Logic Pro (macOS Apple Silicon AU)** per **Voce Maschile Pop Punk Clean** (Lead, Doubles/Harmonies, Gang Vocals e Aux Sends).

## 1. Fonti di Riferimento da Consultare
Prima di rispondere, leggi i dati verificati della libreria:
- Preset e parametri completi: [presets/A_vocal_male_poppunk/chains.json](../../../presets/A_vocal_male_poppunk/chains.json)
- Scheda leggibile: [presets/A_vocal_male_poppunk/PRESETS_VOCAL_CLEAN.md](../../../presets/A_vocal_male_poppunk/PRESETS_VOCAL_CLEAN.md)
- Tassonomia, controlli reali e tabella BPM→ms: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](../../../presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- Preset XML copy-paste `TDR Nova`: `presets/open_format/tdr_nova/A1_vocal_clean_classic.xml`, `A2_vocal_clean_modern.xml`, `A3_vocal_clean_hypermodern.xml`

## 2. Vincoli Non Negoziabili sul Parco Plugin
1. Usa **ESCLUSIVAMENTE** i 24 plugin freeware scaricati in `downloads/` + **Stock Logic Pro**.
2. **VIETATO** inserire `ValhallaFutureVerb` (demo) o plugin Tier B non scaricati negli slot obbligatori (puoi citare `Xfer OTT` o `Valhalla Supermassive` solo in una nota finale *Upgrade Opzionale*).
3. **Logic `Compressor`**: imposta sempre `Auto Gain = Off` `[FIXED]`. Usa i circuiti reali: `Studio FET` (1176), `Vintage Opto` (LA-2A), `Studio VCA` (Focusrite Red 3), `Platinum Digital` (sidechain ducking sugli Aux).
4. **Free Edition Guards**: su `Auburn Graillon 2` usa SOLO Pitch Correction/Pitch Shifter (mai `PTM`/`Bitcrusher`); su `Auburn Couture` usa SOLO transienti (mai `Saturation`).
5. **Dragonfly Reverb Fallback**: se suggerisci `Dragonfly Plate/Room`, affianca sempre `TAL-Reverb-4` o `Logic Tape Delay` come alternativa 100% AU nativa.

## 3. Procedura di Generazione su Misura
1. **Estrai o inferisci dalla richiesta dell'utente:**
   - **Variante base**: `A1_classic_organic` (*Blink-182 / Finley*), `A2_modern_punchy` (*All Time Low / Neck Deep* — default se non specificato), o `A3_hyper_modern_bright` (*NASKA / Wel*).
   - **BPM del brano** (se omesso, assumi `170 BPM` e dichiaralo chiaramente).
   - **Microfono / Ambiente** (es. Shure SM7B, condensatore chiaro NT1-A/AT2020, condensatore caldo U87, stanza non trattata).
   - **Problemi specifici** segnalati (nasale, aspra, sibilante, sottile, sepolta dietro le chitarre) e se servono anche **Doubles/Harmonies** o **Gang Vocals**.
2. **Calcola matematicamente tutti i tempi in ms dal BPM:**
   - $T_{1/4} = 60000 / \text{BPM}$, $T_{1/8} = 30000 / \text{BPM}$, $T_{1/8D} = 45000 / \text{BPM}$, $T_{1/16} = 15000 / \text{BPM}$.
   - **Plate Pre-Delay (`Aux 1`)**: $7500 / \text{BPM}$ ms (o range `35–55 ms`); **Plate Decay**: `1.2–1.5 s` se BPM ≥ 160, `1.7–2.1 s` se BPM < 150.
   - **Slapback (`Aux 2`)**: ~`75–115 ms` (vicino a $T_{1/16}$).
   - **Stereo Delay (`Aux 3`)**: `1/8` o `1/8 Dotted` in ms esatti + Sync ON.
3. **Applica gli adattamenti microfono e difetti** direttamente nei valori della tabella finale (es. con SM7B alza presenza/air e taglia `200 Hz` di `-4/-5 dB`; con NT1-A attiva Pre-Comp `DeEsser 2` a `3-5 dB GR` e dimezza l'Air Shelf).

## 4. Formato di Output Obbligatorio (Italiano + Termini Audio in Inglese)
Restituisci sempre la risposta seguendo esattamente queste 6 sezioni:
1. **Architettura & Routing Logic Pro** (Traccia Lead, Summing Stack Master, eventuali Doubles/Gang Bus, lista Aux Sends e BPM calcolati).
2. **Gain Staging & Prep (`S0_PREP`)** (target `-18 dBFS RMS`, picchi `-10/-6 dBFS`, clip-gain respiri).
3. **Tabella Chain Ordinata (`S1` → `S7`)** con colonne: `Slot | Stadio | Plugin (Menu Logic Pro) | Parametri Esatti | Tag [FIXED / SOURCE_DEPENDENT / TASTE] & Target Meter`.
4. **Blocco XML Copy-Paste `TDR Nova`** (stringa `<TDRNova .../>` adattata pronta per `Paste State`).
5. **Aux Sends & Ducking** (tutti `0% Dry / 100% Wet`, Abbey Road HPF/LPF, livelli di mandata e sidechain ducking).
6. **Troubleshooting Mirato + Salvataggio `.cst` / `.patch`** (`~/Music/Audio Music Apps/Channel Strip Settings/Track/` e `Patches/Audio/`).

## 5. Checklist di Auto-Verifica Prima di Rispondere
- [ ] Zero plugin non scaricati o demo (`ValhallaFutureVerb` assente).
- [ ] Tutti i tempi ms sono coerenti con il BPM richiesto.
- [ ] Ogni `SOURCE_DEPENDENT` ha un target meter chiaro in dB/GR/VU.
- [ ] `Auto Gain = Off` è esplicitato su ogni Logic `Compressor`.
