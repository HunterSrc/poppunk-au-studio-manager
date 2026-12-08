# 🎸 Categoria D — Chitarre Lead & Clean Pop Punk

**Riferimenti Sonori:** Blink-182, Neck Deep, All Time Low, Finley, Sum 41, NASKA.  
**Parco Plugin:** Primary **`BYOD + NAM`** + **Fallback pronto subito** (`Logic Amp Designer / Voxengo Boogex`) + FX scaricati (`MJUC jr.`, `TAL-Chorus-LX`, `TAL-Reverb-4`, `Valhalla FreqEcho`, `Auburn Panagement 2`).  
**Dati Strutturati:** [chains.json](./chains.json)

---

## D1 — `D1_octave_hook_lead` *(Ottave & Riff di Ritornello)*
**Panning:** `Center` (hook strumentale) oppure **Double-Track `65% L / 65% R`** (dentro il muro ritmico 100% L/R).
- **Slot 1 (`S1_CLEANUP`):** `Logic Noise Gate` — morbido (`Rel 110 ms`, `Red -50 dB`) per non mozzare gli slide.
- **Slot 2 (`S2_TONE_AMP`):** `Chowdhury BYOD` → `Tube Screamer` (`Drive 10%`, `Level 82%`, `Tone 65%`) `[TASTE]`.
- **Slot 3 (`S2_TONE_AMP` — Primary):** `Neural Amp Modeler (NAM)` — **Usa un ampli/IR DIVERSO dalle ritmiche!**
  - *TONE3000.com:* `"Marshall JCM800 2203 lead bright"`, `"Vox AC30 Top Boost crunch"`, `"Orange Rockerverb crunch"` + IR `"Marshall 1960A Greenback SM57"`.
  - *Fallback Pronto Subito:* Logic **`Amp Designer`** → `Modern British Stack` o `Sunshine Stack` (`Gain 5.5`, `Bass 4.0`, **`Mid 7.5`**, `Treble 6.2`, `Reverb OFF`).
- **Slot 4 (`S1_CLEANUP`):** `Logic Channel EQ` — **`HPF 140 Hz`** (`24 dB/oct`) `[FIXED]`, `LPF 10 kHz`, `320 Hz -2.0 dB`, **`2.0 kHz +2.0 dB Q 1.4`** `[TASTE]`.
- **Slot 5 (`S3_DYNAMICS`):** `Klanghelm MJUC jr.` — `AUTO`, **`2-3 dB GR`** `[SOURCE_DEPENDENT]`.
- **Sends:** `AUX_D1_SLAP_1_8` **`-13 dB`** · `AUX_D3_GTR_PLATE` **`-19 dB`**.

---

## D2 — `D2_melodic_highgain_solo` *(Assolo Cantabile High-Gain)*
**Panning:** `Center (0)` *(automatizza `GTR_RHYTHM_BUS` a `-1.5 dB` durante l'assolo!)*. **Nessun Gate duro!**
- **Slot 1 (`S2_TONE_AMP`):** `Chowdhury BYOD` → `Tube Screamer` (`Drive 22%`, `Level 88%`, **`Tone 50%`** per evitare tasti alti striduli).
- **Slot 2 (`S2_TONE_AMP` — Primary):** `Neural Amp Modeler (NAM)`
  - *TONE3000.com:* `"Mesa Mark IV Lead calibrated"`, `"Soldano SLO-100 Lead"`, `"EVH 5150 III Red Lead"` + IR **`"Mesa 4x12 V30 R121 SM57 warm"`**.
  - *Fallback Pronto Subito:* Logic **`Amp Designer`** → **`Studio Combo`** (Mesa Mark IV) + `Modern American 4x12` + **`Ribbon 121`** (`Gain 7.0`, `Mid 7.5`, `Treble 5.8`, `Reverb OFF`).
- **Slot 3 (`S1_CLEANUP`):** `Logic Channel EQ` — `HPF 125 Hz`, `LPF 9.0 kHz` `[FIXED]`, Singing Mid **`1.2 kHz +2.0 dB Q 1.2`** `[TASTE]`, dip tasti alti `4.2 kHz -2.0 dB Q 3.5`.
- **Slot 4 (`S3_DYNAMICS`):** `Klanghelm MJUC jr.` — `SLOW` (o `AUTO`), **`3 dB GR`** (sustain fluido su legato/bending).
- **Sends:** `AUX_D2_DOTTED_DELAY` **`-11 dB`** (duckato 3-4 dB!) · `AUX_D3_GTR_PLATE` **`-13 dB`**.

---

## D3 — `D3_emo_clean_arpeggio` *(Intro & Bridge Emo/Pop-Punk Clean)*
**Panning:** `Center` allargata in stereo via `TAL-Chorus-LX`. **Regola Impatto:** tieni l'intro clean `-3/-5 dB` più bassa del ritornello distorto così il drop esplode!
- **Slot 1 (`S2_TONE_AMP` — Primary):** `Neural Amp Modeler (NAM)`
  - *TONE3000.com:* `"Fender Twin Reverb Blackface Clean calibrated"`, `"Roland JC-120 Clean"`, `"Vox AC30 Clean"` + IR `"Fender Twin 2x12 Jensen U87"`.
  - *Fallback Pronto Subito:* Logic **`Amp Designer`** → **`Large Black Panel Combo`** + `2x12` + `Condenser 87` (`Gain 2.8`, `Treble 6.2`, `Spring Reverb OFF`).
- **Slot 2 (`S1_CLEANUP`):** `Logic Channel EQ` — `HPF 100 Hz` (`160 Hz` con band piena), **`LPF 14 kHz`** (lascia aperta l'aria clean!), `300 Hz -2.0 dB`, `8.0 kHz High Shelf +1.5 dB`.
- **Slot 3 (`S3_DYNAMICS`):** `Klanghelm MJUC jr.` — `SLOW/AUTO`, **`3-5 dB GR`** per pareggiare gli arpeggi.
- **Slot 4 (`S6_SPACE_MOD`):** **`TAL-Chorus-LX`** *(Mono→Stereo)* — `Mode I` (o `I+II`), **`Dry/Wet 35%`** `[TASTE]`, `Stereo Width 85%`.
- **Slot 5 (`S6_SPACE_MOD` — opz. bridge):** **`Auburn Panagement 2 (Free)`** — `Far 25%`, `Width 110%`, `Reverb OFF` *(verifica sempre `Correlometer > +0.25`!)*.
- **Sends:** `AUX_D3_GTR_PLATE` **`-9 dB` intro / `-14 dB` band** · `AUX_D4_ATMOS_ECHO` **`-14 dB`** *(alza sull'ultimo accordo prima del ritornello)*.

---

## 🎛️ `GTR_LEAD_BUS` & 4 Aux FX Chitarre
- **`GTR_LEAD_BUS`:** `Channel EQ` (`HPF 105 Hz` / `LPF 13 kHz`) → **`TDR Nova`** (`D_guitar_lead_bus.xml`: Band II `2.8 kHz` **Ext Sidechain = `VOX LEAD`**, `-2/-3 dB GR`) → `TDR Kotelnikov` (`2:1`, `1.5-2 dB GR`) → `Voxengo Correlometer` (`>= +0.30`).
- **`AUX_D1_SLAP_1_8`:** `Logic Stereo Delay` (`1/8` o `95 ms`, `Feedback 15%`, `LC 300 Hz`, `HC 3.5 kHz`, `100% Wet`).
- **`AUX_D2_DOTTED_DELAY`:** `Logic Stereo Delay` (`L: 1/8 Dotted`, `R: 1/4`, `Feedback 28%`, `LC 350 Hz`, `HC 3.0 kHz`, `100% Wet`) → `Logic Compressor [Platinum Digital]` Sidechain Solo (`3-4 dB ducking`).
- **`AUX_D3_GTR_PLATE`:** `TAL-Reverb-4` *(alt: `Dragonfly Plate`)* (`Delay 30 ms`, `Size 0.65`, `LC 350 Hz`, `HC 6.5 kHz`, `100% Wet`).
- **`AUX_D4_ATMOS_ECHO`:** `Valhalla FreqEcho` (`Sync 1/4` o `1/8D`, `Feedback 42%`, **`Shift +0.6 Hz`** [mai > 2 Hz!], `LC 350 Hz`, `HC 4.0 kHz`, `100% Wet`).
