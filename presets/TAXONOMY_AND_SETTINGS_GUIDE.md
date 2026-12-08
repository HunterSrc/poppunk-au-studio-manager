# Tassonomia Multi-Asse & Guida Tecnica ai Setting — Logic Pro Pop Punk

Questo documento definisce lo **standard di classificazione preciso** condiviso da tutti i preset della libreria `presets/` (categorie **A–E**) e dalle **5 Skill dedicate** in `.agents/skills/logic-chain-*`.

---

## 1. I 4 Assi di Classificazione dei Setting

### Asse 1 — Stadio nella Catena di Segnale (`S0` → `S7`)
Ogni slot in Logic Pro è classificato in base alla funzione acustica che svolge nel percorso del segnale:

| Codice | Stadio | Funzione Primaria | Plugin Tipici (24 Scaricati + Stock Logic) |
| :--- | :--- | :--- | :--- |
| **`S0_PREP`** | Prep & Gain Staging | Clip-gain manuale, fase/polarità, calibrazione `-18 dBFS RMS` / `-10 dBFS peak`, editing bleed | Region Gain, `Logic Gain`, `Voxengo Correlometer` |
| **`S1_CLEANUP`** | Cleanup & Utility | Noise Gate, Pitch Tightening, HPF/LPF chirurgici, tagli risonanze/mud pre-comp, pre-de-essing | `Logic Noise Gate`, `kHs Gate`, `Auburn Graillon 2`, `Logic Channel EQ`, `Logic DeEsser 2` |
| **`S2_TONE_AMP`** | Tone Shaping & Amp Sim | Overdrive boost pre-ampli, profili ampli+cab, fallback amp/IR, transient shaping pre-comp | `Chowdhury BYOD`, `Neural Amp Modeler (NAM)`, `Voxengo Boogex`, `Logic Amp Designer`, `Auburn Couture` |
| **`S3_DYNAMICS`** | Controllo Dinamico | Compressione seriale (FET → Opto/Vari-Mu), Bus Glue (VCA/Kotelnikov), Parallel Smash, inline limiting | `Logic Compressor` (Studio FET / Vintage Opto / Vintage VCA / Studio VCA), `TDR Molotok`, `TDR Kotelnikov`, `Klanghelm MJUC jr.`, `kHs Limiter` |
| **`S4_CHARACTER`** | Carattere & Saturazione | Calore valvolare/console, harmonic grit, exciter controllato, soft/hard peak clipping | `Klanghelm IVGI2`, `Voxengo Tube Amp`, `Chowdhury BYOD` (parallel), `kHs Clipper`, `kHs Distortion`, `Logic Phat FX`, `Logic Overdrive` |
| **`S5_DYNAMIC_EQ_DEESS`** | EQ Dinamico, Air & De-Ess | Controllo dinamico palm-mute/asprezza/piatti, vocal pocket sidechain, Air Shelf e De-Esser post-comp | `TDR Nova`, `Logic DeEsser 2`, `Logic Channel EQ` |
| **`S6_SPACE_MOD`** | Spazio, Modulazione & Sends | Aux Sends con filtro Abbey Road (HPF/LPF) e ducking, Plate/Room, BPM Delay, Chorus, Doubler, 3D depth | `Dragonfly Plate/Room`, `TAL-Reverb-4`, `TAL-Chorus-LX`, `Valhalla FreqEcho`, `Valhalla SpaceModulator`, `Auburn Panagement 2`, `Logic Stereo/Tape Delay`, `kHs Haas/Stereo` |
| **`S7_SAFETY_METER`** | Safety & Metering | Limiting di sicurezza True Peak (`-1.0 dBTP`), verifica fase mono, bilanciamento spettro, target LUFS | `Logic Limiter`, `kHs Limiter`, `Voxengo SPAN`, `Voxengo Correlometer`, `Youlean Loudness Meter 2` |

---

### Asse 2 — Profilo Stilistico / Intensità
| Tag | Estetica & Riferimenti | Caratteristiche dei Setting |
| :--- | :--- | :--- |
| **`classic_organic`** | *Blink-182 (Enema / TOYPAJ), Finley, Sum 41* | Dinamica più aperta (`3–5 dB GR`), crunch moderato, pitch correction leggera o spenta, room/slap naturali, HPF piatti più bassi (`100–140 Hz`), zero clipping estremo. |
| **`modern_punchy`** | *All Time Low, Neck Deep, Zakk Cervini / Andrew Wade* | Standard radio/streaming moderno: voce frontale iper-controllata (serial FET → Opto), chitarre double-track serrate con controllo dinamico palm-mute, batteria punchy con parallel smash e soft/hard clipping controllato. |
| **`aggressive_easycore`** | *A Day To Remember, Four Year Strong, NASKA, Wel* | Massima densità: quad-tracking chitarre a gain ridotto, scream/grit con limitazione a stadi e parallel crush filtrato, batteria esplosiva con OH HPF alto (`350–450 Hz`), `kHs Clipper` e room schiacciate. |

---

### Asse 3 — Criticità di Regolazione del Parametro
Ogni singola manopola nei file JSON e nelle schede Markdown riporta uno di questi 3 tag:
- **`[FIXED]`**: Confine strutturale affidabile (es. `Auto Gain = Off`, `Dry 0% / Wet 100%` su Aux, pendenze `24 dB/oct`, circuito compressore, attacco `30 ms` sul Drum Bus). Cambialo solo se scatta una regola di troubleshooting.
- **`[SOURCE_DEPENDENT]`**: Va **sempre tarato sulla tua traccia reale** guardando il meter indicato in `target_meter` (es. `Threshold` per ottenere `4–6 dB GR`, `Input Trim` a `0 dBVU`, frequenza risonante esatta del microfono o nota del rullante).
- **`[TASTE]`**: Macro creativa da adattare all'arrangiamento e al gusto (es. `Drive`, `Air Shelf dB`, livelli di Send, `Dry/Wet` del chorus).

---

### Asse 4 — Matrice di Troubleshooting ("Sintomo → Diagnosi → Intervento")
Ogni variante include **almeno 5 interventi rapidi concreti** collegati agli slot esatti della chain (es. voce nasale/sibilante/sepolta, palm-mute impastati, rullante inscatolato, piatti "icepick", problemi di fase mono).

---

## 2. Inventario Verificato dei Controlli Reali (24 Plugin Scaricati + Stock Logic)

> [!IMPORTANT]
> **Policy Zero-Trial**: `ValhallaFutureVerbOSXDemo_1_0_2.dmg` presente in `downloads/` è una **demo** ed è escluso da ogni chain. Tutti i preset usano **esclusivamente** i 24 plugin freeware permanenti scaricati + Stock Logic Pro.

### A. Plugin Freeware Scaricati (`downloads/`)

| Plugin (`plugin_id`) | Percorso Menu Logic Pro | Controlli Reali Verificati | Avvertenze Free Edition / macOS AU |
| :--- | :--- | :--- | :--- |
| **TDR Nova** (`tdr-nova`) | `Audio Units > Tokyo Dawn Labs > TDR Nova` | 4 bande dinamiche (`Band I–IV`: `FREQ` 10 Hz–40 kHz, `GAIN` ±12 dB, `Q`, `Low S`/`Bell`/`High S`, `THRESHOLD` -60..0 dB, `RATIO` 1:1–∞:1, `ATTACK` 0.1–250 ms, `RELEASE` 5–5000 ms) + `HP`/`LP` (6–24 dB/oct) + `W-Band` + `OUT GAIN` / `DRY MIX` / `EL TRIM` / `DELTA`. | Supporta **Copy State / Paste State XML** via clipboard (vedi `presets/open_format/`). Solo compressione downward nella Free (upward è GE). |
| **TDR Molotok** (`tdr-molotok`) | `Audio Units > Tokyo Dawn Labs > TDR Molotok` | `SC HP` (40–260 Hz), `THRESHOLD` (-48..0 dB), `KNEE`, `ATTACK` (0.1–600 ms; <1 ms genera saturazione armonica), `RELEASE` (5 ms–2.0 s), `RATIO`, selettore `α–β–σ` (`Alpha` aggressivo, `Beta` bus anti-pump, `Sigma` punch ritardato), `MAKEUP`, `DRY MIX`, `OUT GAIN`. | Perfetto per rullante, parallel drum smash e voci raw shout. |
| **TDR Kotelnikov** (`tdr-kotelnikov`) | `Audio Units > Tokyo Dawn Labs > TDR Kotelnikov` | `THRESHOLD` (-60..0 dB), `PEAK CREST` (-24..+24 dB), `SOFT KNEE` (0..+12 dB), `RATIO` (1.1:1–7.0:1), `ATTACK` (0.05–50 ms), `RELEASE PEAK` (1–1000 ms), `RELEASE RMS` (10–5000 ms), `SC HP FREQ` (Off–300 Hz), `STEREO SENS`, `MAKEUP`, `DRY MIX`, `QUALITY` (`Precise`). | Bus glue trasparentissimo per Guitar Bus, Overheads, Master Vocal Bus e Mix Bus. |
| **Klanghelm MJUC jr.** (`klanghelm-mjucjr`) | `Audio Units > Klanghelm > MJUC jr.` | `COMPRESS` (drive + compressione vari-mu), `MAKE-UP` (dB), selettore `TIMING` (`FAST` / `SLOW` / `AUTO`), VU meter cliccabile (`GR`/`OUT` + bypass). | Clicca il logo Klanghelm per attivare `Show & Edit Values`. Ideale su voci clean/raspy e chitarre clean/lead. |
| **Klanghelm IVGI2** (`klanghelm-ivgi2`) | `Audio Units > Klanghelm > IVGI2` | Calibrato a **`0 dBVU = -18 dBFS`**. `TRIM` (input dB), `DRIVE`, `ASYM MIX` (simmetria armonica, NON dry/wet!), `RESPONSE` (`LF+` sinistra / `N` centro / `HF+` destra), `OUTPUT` (dB), `CROSSTALK` (colore console stereo). | Imposta `TRIM` finché il VU bacia `0 dBVU` per lavorare nello sweet spot analogico. |
| **Auburn Sounds Couture** (`auburn-couture`) | `Audio Units > Auburn Sounds > Couture` | **Free sbloccati:** `SHARPEN` (con scala `x1`/`x2`/`x3`), `SPEED`, `FRONT`/`BACK`, `RANGE`, `DETECTOR` (`Flat`/`Human`/`Sybil`), `BASS`, `DRY` (0–100%), `OUTPUT`. | **LOCKED in Free:** modulo Saturation (non usare). |
| **Auburn Sounds Graillon 2** (`auburn-graillon`) | `Audio Units > Auburn Sounds > Graillon 2` | **Free sbloccati:** Pitch Correction (`Enable`, `Correction`, `Smooth`, `Inertia`, `Snap Range`, `Reference` 440 Hz, tastiera 12 note) + Pitch Shifter (`Pitch Shift` ±12 st, `Preserve Formants`) + `Dry Mix`. | **LOCKED in Free:** `PTM` e `Bitcrusher` (non usare). |
| **Auburn Sounds Panagement 2** (`auburn-panagement`) | `Audio Units > Auburn Sounds > Panagement 2` | **Free sbloccati:** Pad XY binaurale (`Pan` + `Far` Distance), `Reverb` (`Size` 20–150%, `Decay` 20–500%, `Wet`), `Width` (0–200%), `Tilt` (±6 dB @ 650 Hz), `LFO`, `Mono Check`. | **LOCKED in Free:** Binaural Delay e PGMT-400 Mod Chip. Controlla sempre `Correlometer` dopo `Width > 110%`. |
| **Chowdhury DSP BYOD** (`chow-byod`) | `Audio Units > Chowdhury DSP > BYOD` | Catena modulare drag-and-drop: Drive (`Tube Screamer`, `Centaur`, `Muff Drive`, `Distortion Plus`, `Dirty Tube`, `Metal Face`), Tone (`TS-Tone`, `Baxandall EQ`, `SVF`), Utility (`Gate`, `Compressor`), Cab (`Amp IRs`). | I preset `.byod` sono **XML** (non JSON). Perfetto come Tube Screamer (`Drive 0%`, `Level 85%`, `Tone 60%`) davanti a NAM o come parallel vocal grit. |
| **Neural Amp Modeler** (`neural-amp-modeler`) | `Audio Units > Steven Atkinson > NeuralAmpModeler` | `Input` (±20 dB), `Gate` (-100..0 dB), EQ (`Bass`/`Middle`/`Treble` 0–10), `Output` (±40 dB), `Normalize`, caricatore `.nam` + caricatore Cab IR `.wav` + Input Calibration `dBu` (v0.7.12+). | Scarica profili `.nam` `[Calibrated]` e IR 4x12 V30 gratuiti da `tone3000.com`. |
| **Voxengo Boogex** (`voxengo-boogex`) | `Audio Units > Voxengo > Boogex` | `Input Gate`, `Drive`, `Pre EQ` / `Emphasis EQ`, `Pre EQ Mix`, `Amp` on/off + `Amp Mix`, `DynaCab`, 61 Cab IR integrati + loader WAV/AIFF, `Reverb`. | Ottimo fallback immediato out-of-the-box senza file esterni + IR loader leggero. |
| **Voxengo Tube Amp** (`voxengo-tubeamp`) | `Audio Units > Voxengo > Tube Amp` | `Mode` (`Mode 1` caldo / `Mode 2` overdrive aggressivo), `Drive` (dB), `Bias` (%), `LP Freq` (Hz, -6 dB/oct), `Dry Mix` (0–100%), `Out Gain` (dB), switch `Sat`. | Fantastico su Drum Room, Parallel Smash Bus e Raw Punk Shout vocals. |
| **Voxengo SPAN** (`voxengo-span`) | `Audio Units > Voxengo > SPAN` | `Slope` (default `4.5 dB/oct`), `Block Size`, `Avg Time`, `Type` (`RT Avg`/`Max`), `Hold`, `Cmd+Drag` per ascoltare bande strette. | Riferimento spettrale su ogni Bus e sul Mix Bus. |
| **Voxengo Correlometer** (`voxengo-correlometer`) | `Audio Units > Voxengo > Correlometer` | `Bands` (4–64), `B/Width`, `Avg Time`, `Scale` (-1..+1). Target verde: **`> +0.3`** (bassi `<200 Hz` vicino a `+0.8..+1.0`). | Obbligatorio su Chitarre L/R, Overheads, Drum Bus e Vocal Doubler. |
| **Dragonfly Reverb** (`dragonfly-plate`, `dragonfly-room`, `dragonfly-hall`) | `Audio Units > Michael Willis > Dragonfly ...` | **Plate:** `Algorithm` (`Simple`/`Nested`/`Tank`), `Dry`/`Wet`, `Width` (50–150%), `Predelay` (0–100 ms), `Decay` (0.1–10 s), `Low Cut`, `High Cut`, `Dampen`. **Room:** aggiunge `Early`/`Late` + `Size` + `Diffuse`. | **Nota macOS AU:** se il `.dmg` GitHub v3.2.10 contiene solo VST/CLAP sul tuo Mac, usa la build AU gratuita di PluginGuru **oppure** sostituisci 1:1 con **`TAL-Reverb-4`** o Logic **`ChromaVerb`** (già 100% AU nativi). |
| **TAL-Reverb-4** (`tal-reverb-4`) | `Audio Units > TAL-Togu Audio Line > TAL-Reverb-4` | `Size`, `Damp`, `Delay` (pre-delay), `Diffuse`, `EQ` (`Low Cut`/`High Cut`), `Stereo Amount`, `Wet`/`Dry`. | Plate 80s rapidissimo e super pulito su voci, chitarre clean e rullante. |
| **TAL-Chorus-LX** (`tal-chorus-lx`) | `Audio Units > TAL-Togu Audio Line > TAL-Chorus-LX` | `Mode I`, `Mode II` (`I+II`), `Dry/Wet` (0–100%), `Stereo Width`, `Volume`. | Chorus Juno-60 per arpeggi emo-punk (D3) e vocal doubler/harmonies. |
| **TAL-Filter-2** (`tal-filter-2`) | `Audio Units > TAL-Togu Audio Line > TAL-Filter-2` | `Filter Type` (LP/HP/BP/Notch), `Target` (`Filter`/`Volume`/`Panorama`), `Sync`, `Depth`, `Envelope Editor`. | Effetti intro "telephone"/radio e transizioni sincronizzate al BPM. |
| **Valhalla FreqEcho** (`valhalla-freqecho`) | `Audio Units > Valhalla DSP, LLC > ValhallaFreqEcho` | `MIX`, `DELAY` (0.01–1000 ms o `Sync`), `SHIFT` (-1000..+1000 Hz; usa `0` o `±0.5..1.5 Hz` per shimmer musicale), `FEEDBACK`, `LOW CUT` (20–3000 Hz), `HIGH CUT` (50–15000 Hz). | Throw delay su finali di ritornello e code emo-punk su chitarre clean. |
| **Valhalla SpaceModulator** (`valhalla-spacemodulator`) | `Audio Units > Valhalla DSP, LLC > ValhallaSpaceModulator` | `MIX`, `RATE`, `DEPTH`, `FEEDBACK`, `MANUAL`, `MODE` (11 algoritmi tra cui `Doubler`, `Symphonic`, `Ensemble`, `ThroughZero`). | Parallel Vocal Doubler (A2/A3) e modulazione chitarre clean. |
| **Kilohearts Essentials** (`khs-*`) | `Audio Units > Kilohearts > kHs ...` | 35 Snapin gratuiti tra cui: **`kHs Clipper`** (peak shaving!), `kHs Gate`, `kHs Compressor`, `kHs Limiter`, `kHs Transient Shaper`, `kHs Distortion`, `kHs Delay`, `kHs Reverb`, `kHs Haas`, `kHs Stereo`, `kHs Filter`, `kHs 3-Band EQ`, `kHs Gain`. | **`kHs Clipper`** ti dà un vero clipper AU Apple Silicon nativo per rullante e Drum Bus senza scaricare altro! |
| **Youlean Loudness Meter 2** (`youlean-loudness-meter`) | `Audio Units > Youlean > Youlean Loudness Meter 2` | `Momentary`, `Short-Term`, `Integrated (LUFS)`, `LRA`, `True Peak Max (dBTP)`. *(Preset streaming sono Pro-only; nella Free leggi direttamente Integrated LUFS e True Peak < `-1.0 dBTP`).* | Controllo finale coerenza energetica strofa/ritornello e Mix Bus (`-9 / -8 LUFS`). |

### B. Stock Logic Pro Affiancati (Verified Circuit Mapping)

| Plugin (`plugin_id`) | Menu Logic Pro | Dettagli Critici Verificati |
| :--- | :--- | :--- |
| **`logic-channel-eq`** | `EQ > Channel EQ` | 8 bande: `HPF` (`6–48 dB/oct`), `Low Shelf`, 4 `Bell`, `High Shelf`, `LPF` (`6–48 dB/oct`), `Analyzer Pre/Post`. |
| **`logic-compressor`** | `Dynamics > Compressor` | **Imposta SEMPRE `Auto Gain = Off`!** I 7 circuiti reali: **`Studio FET`** = *1176 Blackface* (voci/batteria fast peak & smash); **`Vintage FET`** = *1176 Silverface* (più colorato); **`Vintage Opto`** = *LA-2A* (livellamento vocale morbido); **`Vintage VCA`** = *SSL G-Bus* (Drum Bus & Mix Bus glue a `30 ms` attack!); **`Studio VCA`** = *Focusrite Red 3* (pulito/trasparente per vocal bus & toms); **`Classic VCA`** = *dbx 160* (punch diretto senza attack/release); **`Platinum Digital`** = trasparente (perfetto per sidechain ducking sugli Aux!). Output panel: `Distortion` (`Off`/`Soft`/`Hard`/`Clip`) + `Mix` + `Side Chain Filter`. |
| **`logic-deesser-2`** | `Dynamics > DeEsser 2` | `Range = Split`, `Filter = Peak` (sibilanti mirate) o `Low-Pass`/`Shelf` (addolcire alti), `Filter Solo`, `Frequency`, `Threshold`, `Max Reduction`. |
| **`logic-noise-gate`** | `Dynamics > Noise Gate` | `Threshold`, `Reduction` (evita `-100 dB` su voci/rullante!), `Hysteresis`, `Attack`, `Hold`, `Release`, `Lookahead`, **Sidechain Key Filter** (`HPF`/`LPF`). |
| **`logic-stereo-delay`** | `Delay > Stereo Delay` | L/R indipendenti, `Tempo Sync`, `Deviation`, `Low Cut`/`High Cut`, `Feedback`, `Crossfeed`, `Output Mix` (100% Wet su Aux). |
| **`logic-tape-delay`** | `Delay > Tape Delay` | `Tempo Sync` On/Off, `Delay Time` (75–115 ms per vocal slapback), `Feedback`, `Low Cut`/`High Cut`, `Clip Threshold`, `Flutter`. |
| **`logic-phat-fx`** | `Multi Effects > Phat FX` | Disattiva tutti i moduli tranne **`Distortion`** (`Exciter` / `Soft Saturation`) e opzionale `Master Soft Limit` per sheen vocale o soft-clipping rullante. |
| **`logic-overdrive`** | `Distortion > Overdrive` | `Drive` (dB), `Tone` (Hz), `Output` (dB). Ottimo per grit parallelo su voce o leggero soft-clipper. |
| **`logic-amp-designer`** | `Amps and Pedals > Amp Designer` | Fallback chitarre pronto subito: `Modern British Stack` (JCM800), `Modern American Stack` (Dual Rectifier), `High Octane Stack` (tight high-gain), `Studio Combo` (Mark IV lead), `Large Black Panel Combo` (Fender Twin clean). Disattiva sempre il `Reverb` interno! |
| **`logic-limiter`** | `Dynamics > Limiter` | Modalità `Precision` + `True Peak Detection ON`, `Output Level = -1.0 dBTP`, `Lookahead 2 ms` per safety ceiling. |

---

## 3. Tabella Matematica BPM → Millisecondi (Standard Pop Punk / Easycore)

Formule di calcolo usate dalle 5 Skill:
- **1/4 (Semiminima):** $T_{1/4} = 60000 / \text{BPM}$
- **1/8 (Croma):** $T_{1/8} = 30000 / \text{BPM}$
- **1/8 Dotted (Croma puntata):** $T_{1/8D} = 45000 / \text{BPM}$
- **1/16 (Semicroma):** $T_{1/16} = 15000 / \text{BPM}$
- **1/32 (Vocal Pre-Delay naturale):** $T_{1/32} = 7500 / \text{BPM}$ *(o `25–50 ms`)*
- **Snare Plate Decay (`RT60`):** $\approx 1.8 \times T_{1/4}$ *(si spegne prima del backbeat successivo!)*
- **Kick/Snare Comp Release:** $\le 0.35 \times T_{1/8}$ *(recupera a 0 dB prima del colpo successivo)*

| BPM | 1/4 Note | 1/8 Note | 1/8 Dotted | 1/16 Note | Vocal Pre-Delay (1/32–1/16) | Vocal Slapback | Snare Plate Decay (`RT60`) | Shell Comp Release |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **140 BPM** *(Emo/Mid)* | 429 ms | 214 ms | 321 ms | 107 ms | 54 ms | 107 ms | 0.85–1.05 s | 65–85 ms |
| **150 BPM** *(Pop Punk)* | 400 ms | 200 ms | 300 ms | 100 ms | 50 ms | 100 ms | 0.78–0.95 s | 60–80 ms |
| **160 BPM** *(Blink / ATL)* | 375 ms | 188 ms | 281 ms | 94 ms | 47 ms | 94 ms | 0.70–0.85 s | 55–75 ms |
| **170 BPM** *(Neck Deep)* | 353 ms | 176 ms | 265 ms | 88 ms | 44 ms | 88 ms | 0.65–0.78 s | 50–70 ms |
| **175 BPM** *(Modern)* | 343 ms | 171 ms | 257 ms | 86 ms | 43 ms | 86 ms | 0.62–0.74 s | 48–65 ms |
| **180 BPM** *(ADTR / NASKA)* | 333 ms | 167 ms | 250 ms | 83 ms | 42 ms | 83 ms | 0.58–0.70 s | 45–60 ms |
| **190 BPM** *(Easycore)* | 316 ms | 158 ms | 237 ms | 79 ms | 39 ms | 79 ms | 0.52–0.65 s | 38–55 ms |
| **195 BPM** *(Double-Time)* | 308 ms | 154 ms | 231 ms | 77 ms | 38 ms | 77 ms | 0.48–0.60 s | 35–50 ms |

---

## 4. Gain Staging & Target di Riferimento Universali

1. **Ingresso Chain (`S0_PREP`)**: tutte le tracce mono/stereo (voci, DI chitarre, microfoni batteria) vanno livellate via **Region Gain** o `Logic Gain` attorno a **`-18 dBFS RMS` (picchi `-12` / `-6 dBFS`)** prima dello Slot 1. Così `IVGI2`, `MJUC jr.`, `TDR Molotok`, `NAM` e `Logic Compressor` lavorano nella loro zona analogica ottimale senza mai clippare.
2. **Routing Aux Returns (`S6_SPACE_MOD`)**: tutti i riverberi/delay su Aux vanno rigorosamente a **`0% Dry / 100% Wet`**, con filtro Abbey Road (`HPF 250–500 Hz` / `LPF 3.0–7.5 kHz`) e **sidechain ducking** (`Logic Compressor [Platinum Digital]`, `3–6 dB GR`) dove indicato.
3. **Verifica Mono & Fase (`S7_SAFETY_METER`)**: controlla ogni bus stereo con `Voxengo Correlometer` — target **`+0.3` a `+1.0`** (`< 200 Hz` sempre sopra `+0.8`). Controlla il bilanciamento spettrale su `Voxengo SPAN` (`Slope 4.5 dB/oct`) e il headroom su `Youlean Loudness Meter 2` (`True Peak < -1.0 dBTP`).
