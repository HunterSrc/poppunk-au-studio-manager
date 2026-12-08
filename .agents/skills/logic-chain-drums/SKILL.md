---
name: logic-chain-drums
description: >-
  Use this skill whenever the user asks for a Logic Pro preset, Summing Track
  Stack routing, or mixing chain for Pop Punk, Alternative Rock, or Easycore
  Drums (multi-track Kick/Snare/Toms/OH/Room + Parallel Smash + Snare Plate +
  Drum Bus, or All-in-One Stereo Kit for Logic Drummer) using Auburn Couture,
  TDR Nova/Molotok/Kotelnikov, Klanghelm IVGI2, Voxengo Tube Amp, kHs Clipper,
  Dragonfly/TAL-Reverb-4, and Logic Pro Stock plugins.
---

# Logic Pro Chain Generator — Drum Pop Punk (Cat. E)

Genera su richiesta un preset completo per **Batteria Pop Punk / Easycore** in **Logic Pro (macOS Apple Silicon AU)** scegliendo tra **Summing Track Stack Multi-Traccia (`E1`: Kick, Snare, Toms, OH, Room, Parallel Smash, Snare Plate, Drum Bus)** oppure **All-in-One Stereo Kit (`E2`: Logic Drummer / traccia stereo unica)**, tarato esattamente su **BPM** e **intensità**.

## 1. Fonti di Riferimento da Consultare
- Preset e parametri completi: [presets/E_drums_poppunk/chains.json](../../../presets/E_drums_poppunk/chains.json)
- Scheda leggibile: [presets/E_drums_poppunk/PRESETS_DRUMS.md](../../../presets/E_drums_poppunk/PRESETS_DRUMS.md)
- Tassonomia, controlli reali e tabella BPM→ms: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](../../../presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- Preset XML copy-paste `TDR Nova`: `E_drums_snare_cleanup.xml`, `E_drums_overheads_tamer.xml`, `E_drums_bus_master.xml`, `E2_drums_stereo_kit.xml`

## 2. Regole Tecniche Non Negoziabili per Batteria Pop Punk
1. **Parco Plugin Autorizzato**: usa ESCLUSIVAMENTE i 24 plugin scaricati (`Auburn Couture` Free transient-only, `TDR Nova`, `TDR Molotok`, `TDR Kotelnikov`, `Klanghelm IVGI2`, `Voxengo Tube Amp`, **`kHs Clipper`**, `kHs Limiter`, `kHs Gate`, `kHs Transient Shaper`, `Dragonfly Plate`, `TAL-Reverb-4`, `SPAN`, `Correlometer`, `Youlean`) + Stock Logic Pro (`Channel EQ`, `Compressor`, `Noise Gate`, `Phat FX`).
2. **Nomi Esatti Logic `Compressor`**:
   - **`Vintage VCA`** = **SSL G-Bus** (Drum Bus Glue a `Attack 30 ms` + `SC HPF 95 Hz` + `Auto Gain Off`!).
   - **`Studio FET`** = **1176 Blackface** (Kick, Room, Parallel Smash Bus).
   - **`Studio VCA`** = **Focusrite Red 3** (Toms Bus).
3. **Routing Obbligatorio Summing Stack (`E1`)**:
   - Instrada l'uscita di **Parallel Smash Aux (Bus 11)** e **Snare Plate Aux (Bus 12)** **DENTRO** il Summing Stack `DRUM_BUS_MASTER`.
   - **MAI mandare gli Overheads al Parallel Smash Bus!**
   - Su **Stereo Kit (`E2`)**: imposta **`LPF 4.0 kHz (24 dB/oct)`** nel `Channel EQ` pre-smash dell'Aux Bus 11 così schiacci solo cassa e rullante senza far pompare i piatti!
4. **Peak Clipping Pulito**: usa **`kHs Clipper`** (incluso gratis in `Kilohearts Essentials`) per rasare `1.5–3.0 dB` di spike su Snare e Drum Bus (fallback: `Logic Phat FX` Soft Saturation + Soft Limit).

## 3. Procedura di Generazione su Misura
1. **Estrai o inferisci dalla richiesta:**
   - **Architettura**: `E1_summing_stack_multitrack` (default per batteria multi-out / Producer Kit / SSD5 / live) oppure `E2_stereo_kit_all_in_one` (se l'utente usa Logic Drummer stereo / loop stereo / demo veloce) — o una singola sotto-traccia richiesta (es. "solo rullante pop punk").
   - **Intensità**: `classic_organic` (*Blink-182*), `modern_punchy` (*All Time Low / Neck Deep / NASKA* — default), o `aggressive_easycore` (*ADTR / breakdown pesanti*).
   - **BPM del brano** (default `175 BPM` se omesso).
   - **Problemi specifici** (rullante inscatolato o sepolto, piatti icepick, cassa fangosa, kit senza punch, fase OH).
2. **Calcola OBBLIGATORIAMENTE i tempi dal BPM:**
   - **Snare Plate Decay (`RT60`)**: $1.8 \times (60000 / \text{BPM})$ in secondi (es. 160 BPM → `0.68–0.80 s`; 180 BPM → `0.60 s`; 190 BPM → `0.55 s`).
   - **Snare Plate Pre-Delay**: `12–22 ms`.
   - **Release Compressori Kick & Snare**: $\le 0.35 \times (30000 / \text{BPM})$ ms (es. 160 BPM → `60 ms`; 180 BPM → `50 ms`; 190 BPM → `45 ms`).
   - **Release Parallel Smash**: `20–45 ms` (più veloce sopra 180 BPM).
   - In `aggressive_easycore`, includi la nota di automazione `+0.40 s` su Snare Plate Decay nei breakdown half-time.

## 4. Formato di Output Obbligatorio (Italiano + Termini Audio in Inglese)
1. **Architettura Logic Pro & Schema Routing** (Summing Stack + Bus 11 Smash + Bus 12 Plate, + tabella tempi BPM calcolati).
2. **Prep, Fase & Editing (`S0_PREP`)** (polarità vs OH su `Correlometer`, strip-silence Toms).
3. **Tabelle Slot Ordinate (`S1` → `S7`)** per ogni sub-traccia richiesta + `DRUM_BUS_MASTER` + Aux Bus 11 & 12, con tag `[FIXED / SOURCE_DEPENDENT / TASTE]` e target meter GR/LUFS.
4. **Blocchi XML Copy-Paste `TDR Nova`** rilevanti (Snare / OH / Drum Bus / Stereo Kit).
5. **Troubleshooting Mirato + Procedura Salvataggio Summing Stack come `.patch`** (`~/Music/Audio Music Apps/Patches/Audio/` o `Instrument/`).

## 5. Checklist di Auto-Verifica
- [ ] Drum Bus usa **`Vintage VCA` (SSL G-Bus)** con `Attack 30 ms`, `SC HPF >= 80 Hz`, `Auto Gain Off`.
- [ ] Snare Plate Decay e Shell Release sono calcolati matematicamente dal BPM richiesto.
- [ ] Overheads esclusi dal Parallel Smash (o LPF `4.0 kHz` pre-smash su Stereo Kit E2).
- [ ] `Auburn Couture` usa solo il motore transienti (no Saturation); `kHs Clipper` presente per peak shaving; zero plugin demo/non scaricati.
