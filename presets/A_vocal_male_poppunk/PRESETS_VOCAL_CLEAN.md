# 🎤 Categoria A — Voce Maschile Pop Punk (Clean)

**Riferimenti Sonori:** Blink-182, Finley (*A1*), All Time Low, Neck Deep (*A2*), NASKA, Wel (*A3*).  
**Parco Plugin:** 100% basato sui 24 plugin scaricati in `downloads/` + Stock Logic Pro.  
**Dati Strutturati:** [chains.json](./chains.json) · **Tassonomia & BPM:** [TAXONOMY_AND_SETTINGS_GUIDE.md](../TAXONOMY_AND_SETTINGS_GUIDE.md)

---

## 🗺️ Architettura Logic Pro Consigliata

```text
[VOX LEAD (Mono Audio)] ──┬──► Send Aux 1: Plate Ducked (Dragonfly Plate / TAL-Reverb-4) ──┐
[VOX DOUBLES L/R Bus]   ──┼──► Send Aux 2: Slap/Room (Logic Tape Delay / Dragonfly Room) ──┼──► [VOX MASTER Summing Stack]
[GANG VOCALS Bus]       ──┼──► Send Aux 3: BPM 1/8 Delay Ducked (Logic Stereo Delay)     ──┤    (TDR Kotelnikov + Limiter
                          ├──► Send Aux 4: Throw Delay (Valhalla FreqEcho + TAL-Reverb-4)──┤     + SPAN + Correlometer)
                          └──► Send Aux 5: Parallel Doubler/Air (SpaceModulator)         ──┘
```

> [!IMPORTANT]
> **Regole d'Oro Prima di Iniziare:**
> 1. **`S0_PREP`**: Esegui sempre **Region Gain (Clip-Gain)** prima dello Slot 1 per entrare a **`-18 dBFS RMS` (picchi `-10 / -6 dBFS`)**.
> 2. **Logic `Compressor`**: Imposta SEMPRE **`Auto Gain = Off`** `[FIXED]`.
> 3. **`Auburn Graillon 2` & `Couture` (Free)**: Usa solo i moduli sbloccati (niente `PTM`/`Bitcrusher` su Graillon, niente `Saturation` su Couture).

---

## A1 — `A1_classic_organic` *(Blink-182 / Finley)*
**Intensità:** `classic_organic` · **Obiettivo:** Energia punk naturale, corpo nel petto, dinamica viva e zero patina artificiale.

| Slot | Stadio | Plugin (`Percorso Logic`) | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S0_PREP` | **Region Gain** | Target `-18 dBFS RMS` / picchi `-10 a -6 dBFS` `[SOURCE_DEPENDENT]`; respiri `-4/-6 dB` `[TASTE]`. |
| **1** | `S1_CLEANUP` | **Auburn Graillon 2** *(opzionale)* | Scala brano `[SOURCE_DEPENDENT]`, `Correction 30%` `[TASTE]`, `Smooth 45 ms` `[TASTE]`, `Inertia 45%` `[FIXED]`, `Snap 2-3 st` `[FIXED]`. |
| **2** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 90 Hz` (18 dB/oct) `[SOURCE_DEPENDENT]`; Cut mud `260 Hz -3.0 dB Q 2.0` `[SOURCE_DEPENDENT]`; Cut boxy `580 Hz -2.0 dB Q 2.5`; Nasal `1.25 kHz -1.5 dB Q 3.5`. |
| **3** | `S3_DYNAMICS` | **Logic Compressor** *(Studio FET — 1176)* | `Auto Gain Off` `[FIXED]`, `Ratio 4:1` `[FIXED]`, `Attack 10 ms` `[FIXED]`, `Release 75 ms` `[TASTE]`, `Threshold` → **`3-5 dB GR`** (max 7 dB) `[SOURCE_DEPENDENT]`, `Distortion Soft` `[TASTE]`. |
| **4** | `S3_DYNAMICS` | **Klanghelm MJUC jr.** | `TIMING AUTO` `[FIXED]`, `COMPRESS` → **`2-4 dB GR`** `[SOURCE_DEPENDENT]`, `MAKE-UP` level-match `[SOURCE_DEPENDENT]`. |
| **5** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `A1_vocal_clean_classic.xml`)* | B1 `260 Hz` Q 1.8 Dyn `-2 dB` `[SOURCE_DEPENDENT]`; B2 `3.0 kHz` Q 1.0 `+2.0 dB` `[TASTE]`; B3 `3.8 kHz` Q 2.8 Dyn `-2 dB` `[SOURCE_DEPENDENT]`; B4 `11 kHz` High S `+2.0 dB` `[TASTE]`. |
| **6** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** | `Split / Peak` `[FIXED]`, `Freq 6.8 kHz` `[SOURCE_DEPENDENT]`, `Threshold` → **`3-5 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -6 dB` `[FIXED]`. |
| **7** | `S4_CHARACTER` | **Klanghelm IVGI2** | `TRIM` a `0 dBVU` `[SOURCE_DEPENDENT]`, `DRIVE 2.5` `[TASTE]`, `ASYM MIX 6.5` `[FIXED]`, `RESPONSE +0.25 HF+` `[TASTE]`. |

**Aux Sends A1:** `Aux 2 Slap/Room` **`-12 dB`** *(spazio primario)* · `Aux 1 Plate` **`-18 dB`** · `Aux 3 1/8 Delay` **`-20 dB`** · `Aux 4 Throw` **`-8 dB`** *(automatizzato)*.

---

## A2 — `A2_modern_punchy` *(All Time Low / Neck Deep — Standard Consigliato)*
**Intensità:** `modern_punchy` · **Obiettivo:** Voce radio-ready inchiodata al centro sopra muri di chitarre con serial compression 1176 → LA-2A.

| Slot | Stadio | Plugin | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S0_PREP` | **Region Gain** | Livella parole entro `±1.5 dB` (`-18 dBFS RMS`, picchi `-10 dBFS`) `[SOURCE_DEPENDENT]`; respiri `-7 dB` `[TASTE]`. |
| **1** | `S1_CLEANUP` | **Auburn Graillon 2** | `Correction 65%` `[TASTE]`, `Smooth 20 ms` `[TASTE]`, `Inertia 30%` `[FIXED]`, `Snap 3-4 st` `[FIXED]`. |
| **2** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 100 Hz` (24 dB/oct) `[SOURCE_DEPENDENT]`; `240 Hz -3.5 dB Q 2.0`; `520 Hz -2.5 dB Q 2.8`. |
| **3** | `S1_CLEANUP` | **Logic DeEsser 2** *(Pre-Comp)* | `Split / Peak` `[FIXED]`, `6.8 kHz`, `Threshold` → **`2-3 dB GR`** `[SOURCE_DEPENDENT]`. |
| **4** | `S3_DYNAMICS` | **Logic Compressor** *(Studio FET — 1176)* | `Auto Gain Off` `[FIXED]`, `Ratio 8:1` `[FIXED]`, `Attack 3.0 ms` `[FIXED]`, `Release 45 ms` `[FIXED]`, `Threshold` → **`5-8 dB GR`** `[SOURCE_DEPENDENT]`, `Distortion Soft` `[FIXED]`. |
| **5** | `S3_DYNAMICS` | **Logic Compressor** *(Vintage Opto — LA-2A)* | `Auto Gain Off` `[FIXED]`, `Ratio 3.5:1` `[FIXED]`, `Attack 12 ms / Rel Auto` `[FIXED]`, `SC HPF 120 Hz` `[FIXED]`, `Threshold` → **`4-6 dB GR`** `[SOURCE_DEPENDENT]`. |
| **6** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `A2_vocal_clean_modern.xml`)* | B1 `220 Hz` Dyn `-2.5 dB`; B2 `3.0 kHz` Q 3.0 `-1.0 dB` + Dyn `-3 dB` `[SOURCE_DEPENDENT]`; B3 `5.0 kHz` Q 1.2 `+2.5 dB` `[TASTE]`; B4 `11.5 kHz` High S `+3.5 dB` `[TASTE]`. |
| **7** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** *(Post-EQ)* | `Split / Low-Pass (Shelf)` `[FIXED]`, `7.2 kHz`, **`3-5 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -7 dB` `[FIXED]`. |
| **8** | `S4_CHARACTER` | **Klanghelm IVGI2** *(alt: `Voxengo Tube Amp`)* | `TRIM 0 dBVU`, `DRIVE 3.2` `[TASTE]`, `ASYM MIX 7.5` `[FIXED]`, `RESPONSE +0.45 HF+` `[TASTE]`. |

**Aux Sends A2:** `Aux 1 Plate` **`-14 dB`** · `Aux 2 Slap/Room` **`-13 dB`** · `Aux 3 1/8 Delay` **`-16 dB`** · `Aux 4 Throw` **`-6 dB`** *(auto)* · `Aux 5 Doubler/Air` **`-20 dB`** (`+3 dB` nei ritornelli).

---

## A3 — `A3_hyper_modern_bright` *(NASKA / Wel)*
**Intensità:** `aggressive_easycore` · **Obiettivo:** Pitch stretto, sheen commerciale sulle alte (`Phat FX Exciter`), massima densità frontale.

| Slot | Stadio | Plugin | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S0_PREP` | **Region Gain** | Livella entro `±1 dB` (`-16 dBFS RMS`, picchi `-8 dBFS`) `[SOURCE_DEPENDENT]`. |
| **1** | `S1_CLEANUP` | **Auburn Graillon 2** | `Correction 88%` `[TASTE]`, `Smooth 8 ms` `[TASTE]`, `Inertia 18%` `[FIXED]`, `Snap 4-6 st` `[FIXED]`. |
| **2** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 115 Hz` (24 dB/oct) `[SOURCE_DEPENDENT]`; `280 Hz -4.0 dB Q 1.8`; `650 Hz -2.5 dB Q 3.0`. |
| **3** | `S1_CLEANUP` | **Logic DeEsser 2** *(Pre-Comp)* | `Split / Peak`, `7.0 kHz`, **`3-4 dB GR`** `[SOURCE_DEPENDENT]`. |
| **4** | `S3_DYNAMICS` | **Logic Compressor** *(Studio FET)* | `Auto Gain Off`, `Ratio 10:1` `[FIXED]`, `Attack 1.5 ms` `[FIXED]`, `Release 30 ms` `[FIXED]`, **`7-10 dB GR`** `[SOURCE_DEPENDENT]`, `Distortion Soft`. |
| **5** | `S3_DYNAMICS` | **TDR Molotok** *(alt: `Vintage Opto`)* | `Beta` (o `Sigma`) `[TASTE]`, `SC HP 130 Hz` `[FIXED]`, `Ratio 3:1`, `Atk 12 ms / Rel 80 ms`, **`4-6 dB GR`** `[SOURCE_DEPENDENT]`. |
| **6** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `A3_vocal_clean_hypermodern.xml`)* | B1 `200 Hz` Dyn `-2.5 dB`; B2 `3.2 kHz` `-1.5 dB` + Dyn `-4 dB` `[SOURCE_DEPENDENT]`; B3 `5.5 kHz` `+2.5 dB` `[TASTE]`; B4 `11 kHz` High S `+5.0 dB` `[TASTE]`. |
| **7** | `S2_TONE_AMP` | **Auburn Couture (Free)** *(opzionale)* | `SHARPEN +14% (x1)` `[TASTE]`, `DETECTOR Human` `[FIXED]`, `DRY 50%` `[TASTE]` (ridà nitidezza alle consonanti). |
| **8** | `S4_CHARACTER` | **Logic Phat FX** *(Solo Distortion)* | Tutti gli altri moduli `OFF` `[FIXED]`; `Exciter 20%` + `Soft Saturation 12%` `[TASTE]`; `Master Mix 30%`, `Soft Limit OFF`. |
| **9** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** *(Post-Exciter)* | `Split / Shelf`, `7.5 kHz`, **`4-7 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -8 dB` `[FIXED]`. |

**Aux Sends A3:** `Aux 5 Doubler/Air` **`-14 dB`** *(+3 dB nei ritornelli)* · `Aux 1 Plate` **`-13 dB`** · `Aux 3 1/8 Delay` **`-14 dB`** · `Aux 2 Slap` **`-16 dB`** · `Aux 4 Throw` **`-4 dB`** *(auto)*.

---

## 🎛️ Bus Condivisi & Aux Sends (Categoria A)

### Bus di Supporto
- **VOX LEAD MASTER (Summing Stack):** `TDR Kotelnikov` (`Ratio 2:1`, `Peak Crest 6 dB`, `Atk 15 ms`, `SC HP 140 Hz`, **`1.5-2.5 dB GR`**) → `Logic Limiter` (`Precision`, `True Peak ON`, `-1.0 dBTP`, max `0-2 dB GR`) → `Voxengo SPAN` (`4.5 dB/oct`) → `Voxengo Correlometer` (`>= +0.50`).
- **VOX DOUBLES & HARMONIES BUS (Pan 65–100% L/R, `-9 a -6 dB` sotto Lead):** `Channel EQ` (`HPF 220 Hz`, `LPF 10 kHz`, `3.0 kHz -3 dB`) → `Studio FET` (`8:1`, `2 ms`, `40 ms`, **`8-12 dB GR`**) → `DeEsser 2` (`6-10 dB GR`) → *(solo Armonie)* `TAL-Chorus-LX` (`Mode I`, `Wet 25%`).
- **GANG VOCALS BUS (Cori Stadio):** `Channel EQ` (`HPF 320 Hz`, `LPF 9 kHz`, `520 Hz -3 dB`) → `Studio FET` (`12:1`, `1 ms`, `40 ms`, **`10-14 dB GR`**) → `TDR Nova` (`2.8 kHz` Dyn `-4 dB`) → `Voxengo Tube Amp` (`Mode 1`, `Drive +4 dB`, `LP 9 kHz`, `Dry 50%`) → Send `-8 dB` a Room.

### 5 Aux Sends Standard (Tutti `0% Dry / 100% Wet` `[FIXED]`)
1. **`AUX_A1_VOCAL_PLATE`:** `Dragonfly Plate` *(o `TAL-Reverb-4`)* (`Predelay 7500/BPM ms`, `Decay 1.4 s`, `LC 350 Hz`, `HC 7.5 kHz`) → `Channel EQ` (`HPF 400 Hz`, `LPF 7 kHz`, `2.2 kHz -2 dB`) → `Logic Compressor [Platinum Digital]` **Sidechain Lead** (`4:1`, `Atk 5 ms`, `Rel 100 ms`, **`3-5 dB ducking`**).
2. **`AUX_A2_SLAP_ROOM`:** `Logic Tape Delay` (`90 ms` Sync Off, `Feedback 5%`, `LC 300 Hz`, `HC 4 kHz`, `Flutter 10%`) *(oppure `Dragonfly Room`, `Size 12 m`, `Decay 0.55 s`)*.
3. **`AUX_A3_BPM_DELAY`:** `Logic Stereo Delay` (`1/8` o `1/8D`, `Feedback 22%`, `LC 450 Hz`, `HC 3.5 kHz`) → `Logic Compressor [Platinum Digital]` **Sidechain Lead** (`5:1`, **`4-6 dB ducking`**).
4. **`AUX_A4_THROW_DELAY`:** `Valhalla FreqEcho` (`Sync 1/4`, `Feedback 52%`, `Shift +1.0 Hz`, `LC 500 Hz`, `HC 3.0 kHz`) → `TAL-Reverb-4` (`Wet 25%`, `Size 0.65`). Automatizza il Send solo sull'ultima parola!
5. **`AUX_A5_PARALLEL_DOUBLER_AIR`:** `Channel EQ` (`HPF 600 Hz` 24 dB/oct + `10 kHz +4 dB`) → `Valhalla SpaceModulator` (`Mode Doubler`, `Mix 100%`, `Rate 0.35 Hz`, `Depth 35%`) *(o `TAL-Chorus-LX I+II`)* → `DeEsser 2` (`7.5 kHz`, `4-6 dB GR`).

---

## 🎙️ Adattamento Rapido al Microfono & Troubleshooting
- **Shure SM7B:** Taglia `180-260 Hz` di `-4/-5 dB`; Attack FET `5-8 ms`; alza Air Shelf `+4/+6 dB` e `IVGI2 RESPONSE +0.5`.
- **Condensatore Chiaro (NT1-A / AT2020):** Pre-DeEsser `3-5 dB` obbligatorio; dimezza Air Shelf (`max +2 dB @ 13 kHz`); preferisci `Voxengo Tube Amp` (`LP 11 kHz`) a `Phat FX Exciter`.
- **Upgrade Opzionali Tier B (non richiesti):** `Xfer OTT` (`5-12% Depth` su A2/A3) · `Valhalla Supermassive` (su Aux 4 Throw).
