# 🔥 Categoria B — Voce Maschile Pop Punk Sporca (Raspy / Shout / Scream)

**Riferimenti Sonori:** Neck Deep, NASKA, The Story So Far (*B1*), Rise Against, NOFX, Title Fight (*B2*), A Day To Remember, Chunk! No, Captain Chunk! (*B3*).  
**Parco Plugin:** 100% basato sui 24 plugin scaricati in `downloads/` + Stock Logic Pro.  
**Dati Strutturati:** [chains.json](./chains.json) · **Tassonomia & BPM:** [TAXONOMY_AND_SETTINGS_GUIDE.md](../TAXONOMY_AND_SETTINGS_GUIDE.md)

---

## ⚠️ Differenza Fondamentale Rispetto alla Voce Clean (Cat. A)
Le voci sporche, graffiate e urlate concentrano **2–4× più energia armonica tra `1.0 e 3.5 kHz`** e picchi molto più violenti. Usare un preset clean (con boost a 3 kHz e +5 dB di aria) rende la voce dolorosamente aspra. Qui il segreto professionale è:
1. **Controllo spietato 1.0–3.5 kHz** (notch statici in `S1` + clamp dinamico su `TDR Nova` in `S5`).
2. **Limitazione/Compressione a stadi** (1176 → Opto/VCA → `kHs Limiter` inline su B3).
3. **Parallel Grit passa-banda (`300 Hz–5.5 kHz`)** con `DeEsser 2` pre-distorsione così aggiungi cattiveria nei medi senza fango nei bassi né fizz sulle S.
4. **Spazi più corti e scuri** (`LPF 3.8–5.0 kHz`, ducking `-5/-7 dB`).

---

## B1 — `B1_controlled_raspy_grit` *(Neck Deep / NASKA Ritornelli Graffiati)*
**Intensità:** `modern_punchy` · **Obiettivo:** Voce cantata/melodica ma graffiata e spinta, piena di grinta rock senza fatica uditiva.

| Slot | Stadio | Plugin | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S0_PREP` | **Region Gain** | Doma singoli picchi di gola (`-3/-5 dB`), target `-18 dBFS RMS` / picchi `-8 dBFS` `[SOURCE_DEPENDENT]`. |
| **1** | `S1_CLEANUP` | **Auburn Graillon 2** *(cauto / opz.)* | `Correction 35%` `[TASTE]`, **`Smooth >= 45 ms`** `[FIXED]` *(sotto 35 ms il graffiato fa glitch!)*, `Inertia 55%`, `Snap 2 st`. |
| **2** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 100 Hz` (24 dB/oct); `240 Hz -3.5 dB Q 2.0`; Throat Honk `1.05 kHz -2.5 dB Q 3.5`; Rasp Notch `2.8 kHz -2.0 dB Q 4.0` `[SOURCE_DEPENDENT]`. |
| **3** | `S3_DYNAMICS` | **Logic Compressor** *(Studio FET)* | `Auto Gain Off` `[FIXED]`, `Ratio 8:1`, `Atk 2.0 ms`, `Rel 40 ms` `[FIXED]`, **`6-9 dB GR`** `[SOURCE_DEPENDENT]`, `Distortion Soft`. |
| **4** | `S3_DYNAMICS` | **Logic Compressor** *(Vintage Opto — alt: `MJUC jr.`)* | `Auto Gain Off`, `SC HPF 130 Hz`, `Ratio 3.5:1`, `Atk 12 ms / Rel Auto`, **`4-6 dB GR`** `[SOURCE_DEPENDENT]`. |
| **5** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `B1_vocal_dirty_raspy.xml`)* | B1 `400 Hz` Dyn `-2.5 dB`; **B2 `2.8 kHz` Q 2.5 `-1.0 dB` + Dyn `-3/-5 dB`** `[SOURCE_DEPENDENT]`; B3 `5.0 kHz` `+2.0 dB` `[TASTE]`; B4 `11.5 kHz` High S `+2.5 dB` `[TASTE]`. |
| **6** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** | `Split / Peak`, `6.8 kHz`, **`4-6 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -7 dB`. |
| **7** | `S4_CHARACTER` | **Klanghelm IVGI2** | `TRIM 0 dBVU`, `DRIVE 3.5` `[TASTE]`, `ASYM MIX 6.5`, `RESPONSE +0.15` `[FIXED]`. |

**Sends B1:** `Aux B-Grit` **`-12 dB`** · `Aux B1 Slap/Room` **`-12 dB`** · `Aux B2 Dark Plate` **`-16 dB`** · `Aux B3 Throw` **`-18 dB`**.

---

## B2 — `B2_raw_punk_shout` *(Rise Against / NOFX / Skate & Emo Shout)*
**Intensità:** `classic_organic` · **Obiettivo:** Voce urlata cruda, viscerale e urgente con saturazione valvolare reale (`Voxengo Tube Amp`). **Nessuna pitch correction!**

| Slot | Stadio | Plugin | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S0_PREP` | **Region Gain** | Target `-16 dBFS RMS` / picchi `-6 dBFS`. **BYPASS `Graillon 2`** `[FIXED]`. |
| **1** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 120 Hz` (24 dB/oct) / `LPF 15 kHz` (12 dB/oct) `[FIXED]`; `320 Hz -3.5 dB Q 1.8`; Shout Honk `1.3 kHz -3.0 dB Q 3.5` `[SOURCE_DEPENDENT]`. |
| **2** | `S3_DYNAMICS` | **TDR Molotok** *(Alpha Mode)* | `Mode Alpha` `[FIXED]`, `SC HP 140 Hz`, `Ratio 7:1`, `Atk 3.0 ms`, `Rel 50 ms` `[FIXED]`, **`7-10 dB GR`** `[SOURCE_DEPENDENT]`. |
| **3** | `S3_DYNAMICS` | **Logic Compressor** *(Studio VCA — Red 3)* | `Auto Gain Off`, `SC HPF 150 Hz`, `Ratio 4:1`, `Atk 8 ms`, `Rel 70 ms`, **`4-6 dB GR`** `[SOURCE_DEPENDENT]`. |
| **4** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `B2_vocal_dirty_shout.xml`)* | B1 `1.5 kHz` Q 3.0 Dyn `-3 dB`; B2 `3.0 kHz` `-1.5 dB` + Dyn `-4 dB` `[SOURCE_DEPENDENT]`; B3 `4.3 kHz` `+2.0 dB` `[TASTE]`; B4 `9.5 kHz` High S `+1.0 dB` `[TASTE]`. |
| **5** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** *(Pre-Tube Amp!)* | `Split / Peak`, `6.5 kHz`, **`5-7 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -8 dB`. |
| **6** | `S4_CHARACTER` | **Voxengo Tube Amp** | `Mode 1` o `Mode 2` `[TASTE]`, `Drive +6.0 dB`, `Bias 52%`, **`LP Freq 10.5 kHz`** `[FIXED]`, `Dry Mix 50%` `[TASTE]`. |

**Sends B2:** `Aux B-Grit` **`-10 dB`** · `Aux B1 Slap/Room` **`-10 dB`** *(spazio primario)* · `Aux B2 Dark Plate` **`-22 dB` (o OFF)**.

---

## B3 — `B3_easycore_screamed` *(A Day To Remember / Post-Hardcore Breakdowns)*
**Intensità:** `aggressive_easycore` · **Obiettivo:** Blocco di granito vocale in prima linea sopra breakdown quad-tracked, zero cali di volume e zero fischi 1–3.5 kHz.

| Slot | Stadio | Plugin | Parametri Esatti & Classificazione |
| :---: | :--- | :--- | :--- |
| **0** | `S1_CLEANUP` | **kHs Gate** *(alt: `Logic Noise Gate`)* | `Atk 0.5 ms`, `Hold 35 ms`, `Rel 60 ms`, `Floor -30 dB` `[FIXED]`; taglia netto negli stop di breakdown. |
| **1** | `S1_CLEANUP` | **Logic Channel EQ** | `HPF 110 Hz` (`85 Hz` per growl bassi) / `LPF 14 kHz`; `260 Hz -3.5 dB`; **2 Whistle Notches:** `1.4 kHz -4 dB Q 5` e `2.8 kHz -4 dB Q 5` `[SOURCE_DEPENDENT]`. |
| **2** | `S1_CLEANUP` | **Logic DeEsser 2** *(Pre-Comp)* | `Split / Peak`, `6.8 kHz`, **`3-5 dB GR`** `[SOURCE_DEPENDENT]`. |
| **3** | `S3_DYNAMICS` | **Logic Compressor** *(Studio FET)* | `Auto Gain Off`, `Ratio 16:1`, `Atk 1.0 ms`, `Rel 30 ms` `[FIXED]`, **`8-12 dB GR`** `[SOURCE_DEPENDENT]`, `Distortion Soft`. |
| **4** | `S3_DYNAMICS` | **Logic Compressor** *(Vintage Opto)* | `Auto Gain Off`, `SC HPF 140 Hz`, `Ratio 4:1`, `Atk 10 ms / Rel Auto`, **`5-7 dB GR`** `[SOURCE_DEPENDENT]`. |
| **5** | `S3_DYNAMICS` | **kHs Limiter** *(Inline Brickwall)* | Spingi `Input Gain` per **`3-5 dB GR`** costante sui breakdown, compensa `Out Gain`, `Rel 45 ms`, `Lookahead Off/1 ms` `[FIXED]`. |
| **6** | `S5_DYNAMIC_EQ_DEESS` | **TDR Nova** *(XML: `B3_vocal_dirty_scream.xml`)* | B1 `300 Hz` Dyn `-2.5 dB`; **B2 `1.5 kHz` `-1.5 dB` + Dyn `-4 dB`**; **B3 `2.9 kHz` `-2.0 dB` + Dyn `-5 dB`** `[SOURCE_DEPENDENT]`; B4 `5.2 kHz` Bell `+2.0 dB` `[TASTE]`. |
| **7** | `S5_DYNAMIC_EQ_DEESS` | **Logic DeEsser 2** *(Post-Limiting)* | `Split / Low-Pass (Shelf)`, `7.2 kHz`, **`5-7 dB GR`** `[SOURCE_DEPENDENT]`, `Max Red -8 dB`. |
| **8** | `S4_CHARACTER` | **Klanghelm IVGI2** | `TRIM 0 dBVU`, `DRIVE 3.0`, `ASYM MIX 7.0`, `RESPONSE 0.0` `[TASTE]`. |

**Sends B3:** `Aux B-Grit` **`-8 dB`** · `Aux B1 Slap/Room` **`-12 dB`** · `Aux B2 Dark Plate` **`-18 dB`** · `Aux B3 Throw` **`-6 dB`** *(solo stop breakdown)*.

---

## 🔥 Architettura `AUX_B_PARALLEL_GRIT` (Il Segreto delle Voci Sporche)
Instrada l'uscita di questo Aux nel `VOX DIRTY MASTER`:
1. **`Logic Channel EQ` (Pre-Bandpass)** `[FIXED]`: `HPF 350 Hz` (`24 dB/oct`) + `LPF 5.5 kHz` (`18 dB/oct`).
2. **`Logic DeEsser 2` (Pre-Distortion)** `[FIXED]`: `Split / Peak`, `6.8 kHz`, **`6-10 dB GR`** *(azzera le S prima del clipping!)*.
3. **Distorsore (`S4_CHARACTER`)**:
   - **B1:** `Chowdhury BYOD` (`Centaur` o `Tube Screamer`, `Drive 50%`, `Tone 45%`).
   - **B2/B3:** `Chowdhury BYOD` (`Dirty Tube`) oppure **`kHs Distortion`** (`Mode Saturate / Hard Clip`, `Drive 65%`, `Bias 15%`, `Dynamics 20%`, `Mix 100%`).
4. **`Logic Compressor` (`Studio FET` — Parallel Crush)** `[FIXED]`: `Ratio 20:1`, `Atk 0.5 ms`, `Rel 30 ms`, **`12-18 dB GR`**.
5. **`Logic Channel EQ` (Post-Fizz Filter)** `[FIXED]`: `HPF 300 Hz` (`24 dB/oct`) + **`LPF 4.8 kHz` (`24 dB/oct`)** + opzionale `-2.5 dB @ 2.8 kHz`.

### Dirty Spatial Sends (Tutti `100% Wet`, filtrati scuri)
- **`AUX_B1_DIRTY_SLAP_ROOM`:** `Logic Tape Delay` (`75 ms`, `Feedback 5%`, `Clip -6 dB`, `LC 350 Hz`, `HC 3.8 kHz`) *(o `Dragonfly Room`, `Decay 0.45 s`)*.
- **`AUX_B2_DARK_PLATE`:** `TAL-Reverb-4` (`Delay 35 ms`, `Size 0.45` ~1.0 s, `LC 420 Hz`, `HC 4.8 kHz`) → `Logic Compressor [Platinum Digital]` Sidechain Lead (**`5-7 dB ducking`**).
- **`AUX_B3_FILTERED_THROW`:** *(opzionale)* `Logic Overdrive` (`8 dB`, `Tone 2.5 kHz`) → `Valhalla FreqEcho` (`Sync 1/4`, `Feedback 38%`, `LC 500 Hz`, `HC 2.8 kHz`).
