# ⚡ Categoria C — Chitarre Ritmiche Pop Punk (Wall of Guitars)

**Riferimenti Sonori:** Blink-182, Finley (*C1*), All Time Low, Neck Deep (*C2*), A Day To Remember, Four Year Strong, NASKA (*C3*).  
**Parco Plugin:** Primary **`BYOD + NAM`** (con profili `.nam` e IR V30 free da `tone3000.com`) **+ Fallback pronto subito** (`BYOD + Logic Amp Designer / Voxengo Boogex`).  
**Dati Strutturati:** [chains.json](./chains.json)

---

## 🎯 Regole Fondamentali di Tracking & Panning

| Variante | Take Reali | Panning | Regola Gain |
| :--- | :---: | :--- | :--- |
| **C1 Classic Punk Crunch** | 2 take (Double) | `100% L` / `100% R` | Crunch moderato (`4.5–6/10`): power chord aperti e medi vivi. |
| **C2 Modern Tight Double** | 2 take (Double) | `100% L` / `100% R` | High-gain serrato (`5.5–6.5/10`) + `BYOD Tube Screamer` (`Drive 0%`). |
| **C3 Easycore Quad Wall** | **4 take (Quad)** | Pair A: `100% L/R`<br>Pair B: `75–80% L/R` (`-3 dB`) | **-25% / -35% di gain per traccia** (`4–5/10`) + 2 ampli/IR diversi tra Pair A e Pair B! Muta Pair B in strofa, aprilo nei ritornelli/breakdown. |

> [!IMPORTANT]
> **Calibrazione DI & NAM (`S0_PREP`):** Registra DI mono 24-bit a `-18 dBFS RMS` (picchi `-10/-6 dBFS`). Con `NAM v0.7.12+`, imposta l'Input Gain della scheda audio al minimo e inserisci il valore massimo `dBu` dell'ingresso Hi-Z della tua scheda (es. Scarlett `+12 dBu`) nella **Input Calibration** di NAM quando usi catture `[Calibrated]` di TONE3000.

---

## C1 — `C1_classic_punk_crunch` *(Blink-182 / Finley)*
**Intensità:** `classic_organic`
- **Slot 1 (`S1_CLEANUP`):** `Logic Noise Gate` — `Thresh -46 dB` `[SOURCE_DEPENDENT]`, `Reduction -50 dB`, `Atk 3 ms`, `Hold 45 ms`, `Rel 110 ms` `[FIXED]`, `SC HPF 150 Hz / LPF 4 kHz`.
- **Slot 2 (`S2_TONE_AMP` — opzionale):** `Chowdhury BYOD` → `Tube Screamer` (`Drive 5%`, `Level 68%`, `Tone 60%`) `[TASTE]`.
- **Slot 3 (`S2_TONE_AMP` — Primary):** `Neural Amp Modeler (NAM)`
  - *Cerca su TONE3000.com:* `.nam` `"Marshall JCM800 2203 crunch calibrated"` (o `"Mesa Dual Rectifier Vintage crunch"`) + IR `"Marshall 1960A Greenback SM57"` / `"Mesa 4x12 V30 SM57"`.
- **Slot 3 (Fallback Pronto Subito — zero file esterni):**
  - *Logic `Amp Designer`:* **`Modern British Stack`** + `Modern British 4x12` + `Dynamic 57` (bordo cupola), `Gain 6.0`, `Bass 5.0`, `Mid 7.0`, `Treble 6.0`, `Pres 5.5`, **`Reverb OFF`**.
  - *Oppure `BYOD + Voxengo Boogex`:* BYOD `Tube Screamer` → `Metal Face` (crunch moderato) → `Boogex` (`Amp OFF`, IR 4x12 rock integrato, `Wet 100%`).
- **Slot 4 (`S1_CLEANUP`):** `Logic Channel EQ` — `HPF 80 Hz` (`24 dB/oct`), `LPF 10.5 kHz` (`24 dB/oct`), eventuale fizz notch `4.2 kHz -2.0 dB Q 5`.

---

## C2 — `C2_modern_tight_double` *(All Time Low / Neck Deep — Standard Consigliato)*
**Intensità:** `modern_punchy`
- **Slot 1 (`S1_CLEANUP`):** `Logic Noise Gate` — `Thresh -44 dB`, `Reduction -65 dB`, `Atk 1.5 ms`, `Hold 25 ms`, `Rel 60 ms` `[FIXED]`, `SC HPF 180 Hz`.
- **Slot 2 (`S2_TONE_AMP` — obbligatorio):** `Chowdhury BYOD` → `Tube Screamer` (**`Drive 0%`** `[FIXED]`, `Level 88%` `[SOURCE_DEPENDENT]`, `Tone 60%` `[TASTE]`).
- **Slot 3 (`S2_TONE_AMP` — Primary):** `Neural Amp Modeler (NAM)`
  - *Cerca su TONE3000.com:* `"Peavey 5150 Block Letter Red boosted calibrated"` / `"EVH 5150 III Red/Blue calibrated"` / `"Mesa Dual Rectifier Rev G Modern TS9 calibrated"` + IR `"Mesa Oversized 4x12 V30 SM57"` (trucco pro: `5150` su L e `Dual Rectifier` su R bilanciati allo stesso RMS!).
- **Slot 3 (Fallback Pronto Subito):**
  - *Logic `Amp Designer`:* **`Modern American Stack`** (o **`High Octane Stack`**) + `Modern American 4x12` + `Dynamic 57`, `Gain 6.5`, `Bass 4.5`, `Mid 6.0`, `Treble 6.2`, `Pres 6.0`, **`Reverb OFF`**.
  - *Oppure `BYOD + Boogex`:* BYOD `Tube Screamer` → `Metal Face` → `Boogex` (4x12 closed-back IR, `Wet 100%`).
- **Slot 4 (`S1_CLEANUP`):** `Logic Channel EQ` — `HPF 85 Hz` (`24 dB/oct`), `LPF 10.5 kHz` (`24 dB/oct`), trim `420 Hz -2.0 dB Q 2.0`, whistle notch `4.2 kHz -3.0 dB Q 6.0`.

---

## C3 — `C3_easycore_quad_wall` *(A Day To Remember / Breakdown Quad)*
**Intensità:** `aggressive_easycore`
- **Pair A (Outer Core — `100% L / 100% R`, `-18 dBFS RMS`):**
  - `Logic Noise Gate` (`Rel 45 ms`, `Red -75 dB`) → `BYOD Tube Screamer` (`Drive 0%`, `Level 90%`, `Tone 65%`) → **`NAM`** (*EVH 5150 III Blue / 5150 mid-gain boosted* + *Mesa OS 4x12 V30*, **Gain -30%!**) *(Fallback: Logic `Modern American Stack`, `Gain 5.0`)* → `Channel EQ` (`HPF 90 Hz`, `LPF 11 kHz`, notch `4.2 kHz -2.5 dB`).
- **Pair B (Inner Thick Support — `78% L / 78% R`, fader `-3 dB` sotto Pair A):**
  - `Logic Noise Gate` → **`NAM`** (*Marshall JCM800 boosted* o *Dual Rectifier moderate gain* + *Orange PPC412 / Marshall 1960*) *(Fallback: Logic `Modern British Stack`, `Gain 4.8`, `Mid 7.0`)* → `Channel EQ` (**Passa-banda stretto:** `HPF 120 Hz`, `LPF 8.5 kHz`, `420 Hz -2.0 dB`).

---

## 🎛️ `GTR_RHYTHM_BUS` (Summing Track Stack Master — Comune a C1/C2/C3)

| Slot | Stadio | Plugin | Impostazioni Esatte |
| :---: | :--- | :--- | :--- |
| **1** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 80 Hz` (`90 Hz` su Drop C/B, `24 dB/oct`) / `LPF 11 kHz` (`24 dB/oct`) `[FIXED]`. |
| **2** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `C_guitar_rhythm_bus.xml`)* | **Band I (Palm-Mute Tamer):** `230 Hz` Q 1.5, Gain `0 dB`, Dyn ON (`Ratio 3.5:1`, `Atk 10 ms`, `Rel 75 ms`) → **`-3 a -5 dB GR` SOLO sui palm mute** `[SOURCE_DEPENDENT]`.<br>**Band II (Vocal Pocket):** `2.8 kHz` Q 1.4, Dyn ON (**Ext Sidechain = `VOX LEAD`**), **`-2 a -3 dB GR`** `[SOURCE_DEPENDENT]`.<br>**Band III (Fizz Guard):** `4.5 kHz` Q 2.5, Dyn `-1.5/-2.5 dB GR`. |
| **3** | `S3_DYNAMICS` | **TDR Kotelnikov** | `Ratio 2.2:1`, `Atk 20 ms`, `Rel Peak 40 ms / RMS 120 ms`, `SC HP 140 Hz`, **`1.0-2.0 dB GR`** `[FIXED]`. |
| **4** | `S4_CHARACTER` | **Klanghelm IVGI2** *(opz.)* | `Drive 1.0`, `Asym 6.5`, `Response +0.15` `[TASTE]`. |
| **5** | `S7_SAFETY_METER` | **Voxengo Correlometer + SPAN** | Correlazione multibanda **`> +0.30`** (verde) `[FIXED]`; spettro `4.5 dB/oct` senza gobbe a `200 Hz` o picchi a `4.2 kHz`. |
