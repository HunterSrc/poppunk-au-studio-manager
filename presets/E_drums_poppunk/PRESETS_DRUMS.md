# 🥁 Categoria E — Drum Pop Punk (Summing Stack Multi-Traccia + Stereo Kit)

**Riferimenti Sonori:** Blink-182 (*Classic Organic*), All Time Low, Neck Deep, NASKA (*Modern Punchy*), A Day To Remember (*Aggressive Easycore*).  
**Parco Plugin:** 100% basato sui 24 plugin scaricati (`Auburn Couture`, `TDR Nova`, `TDR Molotok`, `TDR Kotelnikov`, `Klanghelm IVGI2`, `Voxengo Tube Amp`, **`kHs Clipper`**, `kHs Limiter`, `Dragonfly Plate`, `TAL-Reverb-4`, `SPAN`, `Correlometer`, `Youlean`) + **Stock Logic Pro** (`Channel EQ`, `Compressor` **Vintage VCA = SSL G-Bus**, **Studio FET = 1176**, **Studio VCA = Red 3**).  
**Dati Strutturati:** [chains.json](./chains.json)

---

## 🗺️ Architettura Summing Track Stack in Logic Pro (`E1`)

```text
[01 Kick]      ──┐                                   ├──► Send Bus 11 (0 dB): Parallel Smash Aux ──┐
[02 Snare]     ──┼──► Send Bus 12: Snare Plate Aux ──┤                                             ├──► [DRUM_BUS_MASTER]
[03 Toms Bus]  ──┤                                   └──► Send Bus 11: Parallel Smash Aux ─────────┘    (TDR Nova → Vintage VCA 30 ms
[04 Overheads] ──┼──► (MAI mandare OH al Parallel Smash!)                                                → IVGI2 → kHs Clipper → Meter)
[05 Room Mics] ──┴──► Diretto al Drum Bus (fader -14/-11/-9 dB)
```
> [!IMPORTANT]
> **Regola Routing Logic Pro:** Imposta l'uscita sia di **Bus 11 (Parallel Smash)** sia di **Bus 12 (Snare Plate)** verso l'ingresso interno del Summing Stack `DRUM_BUS_MASTER` così il compressore SSL (`Vintage VCA`), `IVGI2` e `kHs Clipper` incollano insieme dry + smash + plate, e salvando lo stack come **`.patch`** porti dietro TUTTO in 1 clic!

---

## ⏱️ Regola d'Oro sui Tempi BPM Pop Punk (160–195 BPM)
| Tempo | Snare Plate Decay (`RT60`) | Snare Pre-Delay | Release Kick / Snare Comp | Release Parallel Smash |
| :--- | :--- | :--- | :--- | :--- |
| **160 BPM** *(Blink / ATL)* | **0.70–0.85 s** | 18–23 ms | **55–75 ms** | 35–50 ms |
| **170 BPM** *(Neck Deep)* | **0.65–0.78 s** | 16–22 ms | **50–70 ms** | 30–45 ms |
| **180 BPM** *(ADTR / NASKA)* | **0.58–0.70 s** | 14–20 ms | **45–60 ms** | 25–35 ms |
| **190+ BPM** *(Easycore)* | **0.50–0.62 s** | 12–18 ms | **35–55 ms** | 15–25 ms |

---

## E1 — Summing Stack Multi-Traccia *(Valori: Classic / **Modern** / Easycore)*

### 1. Kick (`DRUM 01`)
1. **`Logic Channel EQ`:** `HPF 25 / 28 / 32 Hz` (`24 dB/oct`), `LPF 11 kHz` (`12 dB/oct`), scavo mud **`380 Hz -3.5 / -5.5 / -7.5 dB`** (`Q 1.8`), sub punch **`62 Hz +2.5 / +3.5 / +4.5 dB`**, beater click **`4.5 kHz +2.5 / +4.5 / +6.0 dB`**.
2. **`Auburn Couture (Free)`:** `Sharpen +15% / +30% / +45% (x2)`, `Front -45% / -65% / -75%` *(alt: `kHs Transient Shaper`)*.
3. **`Logic Compressor [Studio FET]`:** `Auto Gain Off`, `SC HPF 80 Hz`, `Ratio 4:1 / 5:1 / 6:1`, **`Attack 25 / 20 / 15 ms`**, `Release 80 / 60 / 45 ms`, **`3-4 / 5-7 / 7-10 dB GR`**, `Dist Off / Soft / Hard`.
4. **`Klanghelm IVGI2`:** `Drive 1.5 / 2.5 / 3.8`, `Asym 6.0 / 7.5 / 8.5`, `Resp -0.3 / 0.0 / +0.2`.
- **Send:** `Bus 11 Parallel Smash` = **`0.0 dB`**.

### 2. Snare (`DRUM 02`)
1. **`TDR Nova`** *(XML: `E_drums_snare_cleanup.xml`)*: `HPF 85 / 95 / 110 Hz`, **B1 `520 Hz` Q 3.0** `-2 / -3 / -4 dB` + Dyn `-2.5 dB` (uccide il cartone/ring).
2. **`Auburn Couture (Free)`:** `Sharpen +18% / +35% / +50% (x2)`, `Front -40% / -55% / -70%`.
3. **`TDR Molotok`:** `Mode Sigma / Sigma-Beta / Alpha`, `Ratio 4:1 / 6:1 / 8.5:1`, **`Attack 25 / 18 / 12 ms`**, `Release 90 / 65 / 45 ms`, **`4-5 / 6-8 / 9-12 dB GR`** *(alt: `Logic Studio FET`)*.
4. **`Logic Channel EQ`:** Chest **`205 Hz +2.5 / +4.0 / +5.0 dB`** (`Q 1.4`), Crack **`4.0 kHz +2.5 / +4.0 / +5.5 dB`** (`Q 1.2`), Cordiera `8.5 kHz +2 / +3 / +4 dB`.
5. **`kHs Clipper`:** Peak shave **`1.0 / 2.0 / 3.0 dB`** (rende il rullante potentissimo senza saturare il Mix Bus!).
- **Sends:** `Bus 11 Parallel Smash` = **`0.0 dB`** · `Bus 12 Snare Plate` = **`-12 / -9 / -7 dB`**.

### 3. Toms (`DRUM 03 — Pan Rack L 35% / Floor R 55%`)
- **Regola Andrew Wade (`S0_PREP`):** Strip-silence manuale tra i fill (`5 ms` fade-in, `200–350 ms` fade-out)!
1. **`Logic Channel EQ`:** Rack `HPF 95 Hz` / Floor `HPF 60 Hz`, `LPF 11 kHz`, scavo boxy **`420 Hz -4 / -6 / -8 dB`**, fondamentale `+3.5 dB`, stick slap `4.2 kHz +2.5 / +4.0 / +5.5 dB`.
2. **`Auburn Couture (Free)`:** `Sharpen +12% / +25% / +38%`, `Front -50%`.
3. **`Logic Compressor [Studio VCA — Red 3]`:** `Ratio 3 / 4 / 5:1`, `Attack 28 ms`, `Release 100 / 75 / 55 ms`, `4-6 dB GR`.
4. **`Klanghelm IVGI2`:** `Drive 1.5 / 2.5 / 3.5`, `Asym 6.5`.
- **Sends:** `Bus 11 Smash` **`-2 / 0 / 0 dB`** · `Bus 12 Plate` **`-14 / -11 / -9 dB`**.

### 4. Overheads & Cymbals (`DRUM 04 — Pan 85-100% L/R`)
1. **`Logic Channel EQ`:** **HPF critico per stile:** **`120 Hz` (Classic) / `280 Hz` (Modern) / `420 Hz` (Easycore)** (`24 dB/oct`), `600 Hz -3 dB`, `LPF 16.5 kHz`.
2. **`TDR Nova`** *(XML: `E_drums_overheads_tamer.xml` — Soothe2 freeware)*: **B1 `3.2 kHz`** Dyn `-2.5/-4.5 dB`; **B2 `5.5 kHz`** `-1 dB` + Dyn `-3/-6 dB`; **B3 `9.0 kHz`** Dyn `-2/-3.5 dB`.
3. **`TDR Kotelnikov`:** `Ratio 2.5:1`, `Peak Crest 4 dB`, `Atk 8 ms`, `SC HP 150 Hz`, **`2-3 dB GR`**.
4. **`Klanghelm IVGI2`:** `Drive 1.5`, `Asym 8.0`, **`Response +0.4 HF+`** *(addolcisce i piatti tipo nastro)*.
- **Sends:** **NESSUNO** (mai al Parallel Smash!). Verifica `Correlometer > +0.40`.

### 5. Room Mics (`DRUM 05 — Blend -14 / -11 / -9 dB`)
1. **`Logic Channel EQ`:** `HPF 90 / 120 / 150 Hz`, `380 Hz -4.5 dB`, **`LPF 9.5 / 7.5 / 6.0 kHz`** *(evita piatti a rumore bianco)*.
2. **`Logic Compressor [Studio FET]`:** `SC HPF 120 Hz`, `Ratio 8 / 12 / 20:1`, `Atk 10 / 3 / 0.5 ms`, `Rel 70 / 45 / 25 ms`, **`6-8 / 10-14 / 15-20 dB GR`**, `Dist Soft / Hard / Clip`.
3. **`Voxengo Tube Amp`:** `Drive +3 / +6 / +9.5 dB`, `Bias 35 / 50 / 65%`, `LP 9 / 7.5 / 6 kHz`.

### 6. Aux Condivisi (`Bus 11 Smash` & `Bus 12 Snare Plate`)
- **`AUX_E_PARALLEL_SMASH` (Bus 11, blend `-18 / -13 / -9 dB`):** `Channel EQ` (`HPF 45 Hz`, `400 Hz -3.5 dB`, `LPF 10 kHz`) → **`Logic Studio FET`** (`20:1`, `Atk 0.5 ms`, `Rel 30 ms`, `SC HPF 90 Hz`, **`14-18 dB GR`**, `Dist Hard`) *(alt: `TDR Molotok Alpha`)* → `Voxengo Tube Amp` (`Drive +7 dB`, `LP 8 kHz`).
- **`AUX_E_SNARE_PLATE` (Bus 12):** `Channel EQ` (`HPF 400 Hz`, `LPF 7 kHz`) → **`Dragonfly Plate`** *(alt: `TAL-Reverb-4`)* (`Tank`, `0% Dry / 100% Wet`, `Predelay 18 ms`, **`Decay 1.8 × 60000/BPM`**, `Damp 5.5 kHz`).

### 7. `DRUM_BUS_MASTER` (Summing Stack Master)
1. **`TDR Nova`** *(XML: `E_drums_bus_master.xml`)*: `HPF 25 Hz`, B1 `360 Hz` `-1 dB` + Dyn `-1.5 dB`, B2 `4.8 kHz` Dyn `-2 dB`.
2. **`Logic Compressor [Vintage VCA — SSL G-Bus!]`:** `Auto Gain Off`, `SC HPF 95 Hz`, `Ratio 2:1 (Classic) / 4:1 (Modern/Easy)`, **`Attack 30 ms`** `[FIXED]`, `Release Auto` (o `65 ms` Easy), **`2.5-3.5 dB GR`**, `Dist Soft/Clip`.
3. **`Klanghelm IVGI2`:** `Drive 1.2 / 2.0 / 3.0`, `Asym 7.0 / 6.0 / 4.5`, `Crosstalk -75 dB`.
4. **`kHs Clipper`:** Peak shave **`1.0 / 2.0 / 3.0 dB`**.
5. **`kHs Limiter` (`-1.0 dBFS`, max `1 dB` safety) + `SPAN` + `Correlometer` (`> +0.30`) + `Youlean` (`-10 / -8.5 LUFS` solo coro)**.

---

## E2 — All-in-One Stereo Kit *(Logic Drummer / Traccia Unica Stereo)*
1. **`TDR Nova`** *(XML: `E2_drums_stereo_kit.xml`)*: `HPF 28 Hz`, `LPF 16.5 kHz`, B1 `65 Hz +2.5 dB`, B2 `350 Hz -3 dB` + Dyn `-1.5 dB`, B3 `3.5 kHz +2.0 dB`, **B4 `5.5 kHz` Dyn `-4 dB`** (doma piatti).
2. **`Auburn Couture (Free)`:** `Sharpen +18%`, `Front -40%`, `Dry 20%` *(mai > +30% o i piatti pungono)*.
3. **`Logic Compressor [Vintage VCA — SSL]`:** `4:1`, `Atk 30 ms`, `Rel Auto`, **`SC HPF 95 Hz`**, **`3-4 dB GR`**.
4. **`Klanghelm IVGI2`:** `Drive 2.2`, `Asym 6.0`, `Resp +0.25 HF+`.
5. **`kHs Clipper`** (`2 dB` shave) → **`kHs Limiter`** (`-1.0 dBFS`).
- **Trucco Parallel Smash su Stereo Kit:** Manda a `Bus 11 Parallel Smash` e imposta **`LPF 4.0 kHz (24 dB/oct)`** nel `Channel EQ` pre-smash così schiacci SOLO cassa e rullante senza mai toccare i piatti!
