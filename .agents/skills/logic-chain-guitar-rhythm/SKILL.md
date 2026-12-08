---
name: logic-chain-guitar-rhythm
description: >-
  Use this skill whenever the user asks for a Logic Pro preset, signal chain,
  or amp/bus setup for Pop Punk, Alternative Rock, or Easycore Rhythm Guitars
  (double-tracked or quad-tracked Wall of Guitars; Blink-182, Finley, All Time
  Low, Neck Deep, A Day To Remember, NASKA) using BYOD, Neural Amp Modeler
  (NAM), Voxengo Boogex, TDR Nova, TDR Kotelnikov, and Logic Pro Stock plugins.
---

# Logic Pro Chain Generator — Chitarre Ritmiche Pop Punk (Cat. C)

Genera su richiesta un preset completo per **Chitarre Ritmiche Pop Punk** in **Logic Pro (macOS Apple Silicon AU)**: singole tracce DI (con **Primary Rig `BYOD + NAM`** + **Fallback immediato `BYOD + Logic Amp Designer / Voxengo Boogex`**) + **Summing Stack `GTR_RHYTHM_BUS`**.

## 1. Fonti di Riferimento da Consultare
- Preset e parametri completi: [presets/C_guitar_rhythm_poppunk/chains.json](../../../presets/C_guitar_rhythm_poppunk/chains.json)
- Scheda leggibile: [presets/C_guitar_rhythm_poppunk/PRESETS_GUITAR_RHYTHM.md](../../../presets/C_guitar_rhythm_poppunk/PRESETS_GUITAR_RHYTHM.md)
- Tassonomia e controlli reali: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](../../../presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- Preset XML copy-paste `TDR Nova` Bus: `presets/open_format/tdr_nova/C_guitar_rhythm_bus.xml`

## 2. Regole Tecniche Non Negoziabili per Ritmiche Pop Punk
1. **Parco Plugin Autorizzato**: usa ESCLUSIVAMENTE i 24 plugin scaricati (`BYOD`, `NAM`, `Boogex`, `TDR Nova`, `TDR Kotelnikov`, `IVGI2`, `Correlometer`, `SPAN`, `kHs Gate`) + Stock Logic Pro (`Gain`, `Noise Gate`, `Amp Designer`, `Channel EQ`). Cita `Ignite Emissary + NadIR` solo come *Upgrade Opzionale Tier B*.
2. **Doppia Opzione Amp Sim Obbligatoria**: fornisci SEMPRE sia il **Primary Rig (`BYOD + NAM` con termini di ricerca `.nam` e IR V30 su `tone3000.com`)** sia il **Fallback Pronto Subito** (`Logic Amp Designer` / `Voxengo Boogex`, senza file esterni).
3. **Disciplina Tracking & Panning**:
   - Mai duplicare una sola take col trucco Haas: servono sempre take reali distinte.
   - Su **Quad-Track (`C3`)**: imponi la regola **-25%/-35% gain per traccia**, ampli/IR contrastanti tra Pair A (`100% L/R`) e Pair B (`75–80% L/R`, `-3 dB`, bandpass `120 Hz–8.5 kHz`).
   - Zero riverbero/delay sulle chitarre ritmiche (`Amp Designer Reverb = OFF`).
4. **Controllo Dinamico Palm-Mute + Vocal Pocket**: includi sempre `TDR Nova` su `GTR_RHYTHM_BUS` (Banda 1 `180–320 Hz` per chug, Banda 2 `2.0–3.5 kHz` con **Ext Sidechain da `VOX LEAD`**) e verifica fase con `Voxengo Correlometer` (`> +0.30`).

## 3. Procedura di Generazione su Misura
1. **Estrai o inferisci dalla richiesta:**
   - **Variante**: `C1_classic_punk_crunch` (*Blink-182 / Finley / JCM800*), `C2_modern_tight_double` (*All Time Low / Neck Deep / 5150 & Recto* — default), o `C3_easycore_quad_wall` (*ADTR / Quad-Track breakdown*).
   - **Accordatura / Chitarra** (es. Standard E, Drop D, Drop C/B — alza HPF Bus a `90 Hz` e centra il palm-mute tamer su `180–220 Hz` per Drop C/B!).
   - **BPM** (per tarare Release del Noise Gate `35–110 ms` e Release di `TDR Nova` `55–90 ms` sui chug in ottavi/sedicesimi).
   - **Problemi descritti** (palm mute impastati, fizz 4–8 kHz, coprono la voce, suonano esili o fuori fase).
2. **Calibrazione NAM**: ricorda sempre la regola `Input Calibration dBu` della scheda audio + picchi DI `-10/-6 dBFS`.

## 4. Formato di Output Obbligatorio (Italiano + Termini Audio in Inglese)
1. **Architettura & Panning Logic Pro** (Numero tracce reali, panning L/R, Summing Stack `GTR_RHYTHM_BUS`).
2. **DI Prep & NAM Calibration (`S0_PREP`)**.
3. **Chain Singola Traccia (`S1` → `S4`) — Primary (`BYOD + NAM` + profili TONE3000) + Fallback Pronto Subito (`Amp Designer / Boogex`)** con tag `[FIXED / SOURCE_DEPENDENT / TASTE]`.
4. **Chain `GTR_RHYTHM_BUS` (`S1` → `S7`)** + **Blocco XML Copy-Paste `TDR Nova`**.
5. **Troubleshooting Mirato + Salvataggio `.cst` / `.patch`**.

## 5. Checklist di Auto-Verifica
- [ ] Presenti sia Primary (`BYOD + NAM`) sia Fallback pronto subito (`Amp Designer / Boogex`).
- [ ] `BYOD Tube Screamer` ha `Drive 0%` su C2/C3 per massima definizione.
- [ ] `TDR Nova` dinamico palm-mute + vocal pocket e `Voxengo Correlometer` inclusi sul Bus.
- [ ] Zero riverberi/delay sulle ritmiche; zero plugin non scaricati o demo.
