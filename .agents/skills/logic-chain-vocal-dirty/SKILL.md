---
name: logic-chain-vocal-dirty
description: >-
  Use this skill whenever the user asks for a Logic Pro preset, signal chain,
  or mixing settings for Dirty, Raspy, Shouted, or Screamed Male Pop Punk /
  Easycore / Skate Punk / Post-Hardcore vocals (e.g., Neck Deep raspy, NASKA
  grit, Rise Against shout, A Day To Remember screams) using the workspace's
  24 downloaded freeware AU plugins plus Logic Pro Stock plugins.
---

# Logic Pro Chain Generator — Voce Maschile Pop Punk Sporca (Cat. B)

Genera su richiesta un preset completo e pronto da copiare in **Logic Pro (macOS Apple Silicon AU)** per **Voce Maschile Pop Punk Sporca** (*Raspy Grit, Raw Punk Shout, Easycore Screamed*) comprensivo di **Parallel Grit/Crush Aux passa-banda** e **Dirty Spatial Sends**.

## 1. Fonti di Riferimento da Consultare
- Preset e parametri completi: [presets/B_vocal_male_dirty/chains.json](../../../presets/B_vocal_male_dirty/chains.json)
- Scheda leggibile: [presets/B_vocal_male_dirty/PRESETS_VOCAL_DIRTY.md](../../../presets/B_vocal_male_dirty/PRESETS_VOCAL_DIRTY.md)
- Tassonomia, controlli reali e tabella BPM→ms: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](../../../presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- Preset XML copy-paste `TDR Nova`: `presets/open_format/tdr_nova/B1_vocal_dirty_raspy.xml`, `B2_vocal_dirty_shout.xml`, `B3_vocal_dirty_scream.xml`

## 2. Regole Tecniche Non Negoziabili per Voci Sporche
1. **Parco Plugin Autorizzato**: usa ESCLUSIVAMENTE i 24 plugin freeware in `downloads/` + Stock Logic Pro (mai `ValhallaFutureVerb` demo; eventuali upgrade Tier B solo in nota finale).
2. **Controllo 1.0–3.5 kHz Obbligatorio**: non applicare boost generici a `3 kHz` o `+5 dB` di aria! Usa sempre notch statici in `S1` + clamp dinamico rigoroso su `TDR Nova` (`2.0–3.5 kHz`, `-3/-6 dB GR`).
3. **Disciplina Pitch Correction**:
   - Su `B1_controlled_raspy_grit`: `Auburn Graillon 2` solo leggero con `Smooth >= 40 ms` (altrimenti il graffiato fa glitch).
   - Su `B2_raw_punk_shout` e `B3_easycore_screamed`: **BYPASS totale di `Graillon 2`** `[FIXED]`.
4. **Regola Anti-Fizz su `AUX_B_PARALLEL_GRIT`**: inserisci SEMPRE **Pre-EQ Bandpass (`HPF 350 Hz / LPF 5.5 kHz`) + `Logic DeEsser 2` (`6-10 dB GR`) PRIMA** del distorsore (`BYOD` / `kHs Distortion` / `Voxengo Tube Amp`), e **Post-EQ `LPF 4.5-5.0 kHz (24 dB/oct)` DOPO**.
5. **Logic `Compressor`**: `Auto Gain = Off` `[FIXED]` su ogni istanza.

## 3. Procedura di Generazione su Misura
1. **Identifica dalla richiesta dell'utente:**
   - **Variante**: `B1_controlled_raspy_grit` (*cantato graffiato stile Neck Deep / NASKA* — default), `B2_raw_punk_shout` (*urlato grezzo skate/emo punk*), o `B3_easycore_screamed` (*scream/fry/growl da breakdown con `kHs Limiter` inline*).
   - **BPM del brano** (default `175 BPM` se non specificato).
   - **Microfono** (es. SM7B, SM58, condensatore brillante) e **difetti della registrazione** (es. nasale, tagliente, sibilanti distorte, sepolta sui breakdown, troppo magra).
2. **Calcola i tempi dal BPM:**
   - `Dark Plate (Aux B2)`: Decay corto (`0.9–1.1 s` sopra 170 BPM, `1.1–1.3 s` sotto 160 BPM), Pre-Delay `30–45 ms`, ducking `-5/-7 dB`.
   - `Dirty Slap (Aux B1)`: `65–95 ms` filtrato scuro (`LPF 3.8 kHz`).
   - `Throw Delay (Aux B3)`: `1/4` (`60000 / BPM` ms) o `1/8` (`30000 / BPM` ms) automatizzato solo sugli stop.
3. **Applica gli adattamenti richiesti** direttamente nei parametri della chain e nel blocco XML `TDR Nova`.

## 4. Formato di Output Obbligatorio (Italiano + Termini Audio in Inglese)
1. **Architettura & Routing Logic Pro** (Traccia Dirty Lead, Summing Stack Master, `AUX_B_PARALLEL_GRIT`, Spatial Sends e tempi BPM).
2. **Gain Staging & Prep (`S0_PREP`)** (clip-gain growl vs fry, gate breakdown se B3).
3. **Tabella Chain Principale (`S1` → `S7`)** con percorso Logic Pro, parametri esatti, range sicuro, tag `[FIXED / SOURCE_DEPENDENT / TASTE]` e target meter.
4. **Ricetta Completa `AUX_B_PARALLEL_GRIT`** (Pre-Bandpass → Pre-DeEsser → Distorsore → Parallel Crush FET → Post-LPF).
5. **Blocco XML Copy-Paste `TDR Nova`** pronto per `Paste State`.
6. **Dirty Spatial Sends + Troubleshooting Mirato + Salvataggio `.cst` / `.patch`**.

## 5. Checklist di Auto-Verifica
- [ ] Solo plugin autorizzati (zero demo, zero plugin non scaricati).
- [ ] `Graillon 2` disattivato su B2/B3 o con `Smooth >= 40 ms` su B1.
- [ ] Pre-DeEsser e Post-LPF presenti su `AUX_B_PARALLEL_GRIT`.
- [ ] Nessun boost imprudente a `2.5–3.5 kHz`.
