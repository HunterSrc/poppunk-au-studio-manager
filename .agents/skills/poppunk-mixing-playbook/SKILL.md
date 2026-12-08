---
name: poppunk-mixing-playbook
description: >-
  Use this skill when selecting, evaluating, or documenting free audio plugins,
  signal chains, or mixing guides for Alternative Rock, Pop Punk, Easycore, and
  Emo Punk production (references: All Time Low, Neck Deep, Wel, Finley, NASKA)
  inside PopPunk AU Studio Manager.
---

# Pop Punk, Alternative Rock & Easycore Mixing Playbook

This skill encodes the verified production and mixing standards used to curate plugins and build `POPPUNK_PLAYBOOK` in `backend/catalog_seed.py`.

## Core Aesthetic & Reference Artists
- **Genres**: Alternative Rock, Pop Punk, Easycore, Emo Punk.
- **Reference Artists**: All Time Low, Neck Deep, Wel, Finley, NASKA.
- **Methodology Sources**: Modern high-energy rock/pop-punk workflows (*Nail The Mix*, *URM Academy*, Andrew Wade).
- **Sound Goal**: Punchy, hyper-intelligible upfront vocals sitting cleanly over a tight wall of high-gain guitars, clanky split-signal bass, and hard-hitting hybrid drums.

## Essential Tool Categories (3 Macro-Areas)
Every plugin candidate must clearly serve one of these 3 macro-areas in the catalog:
1. **`01_Produzione`**: Punchy rock/punk drum samplers (`SSD5 Free`, `MT Power Drum Kit 2`), hybrid/wavetable synths for Easycore hooks & sub-drops (`Surge XT`, `Vital`), acoustic/emo textures (`Spitfire LABS`, `Decent Sampler`), creative FX/transitions (`Kilohearts Essentials`).
2. **`02_Mixaggio`**: Dynamic surgical EQ (`TDR Nova`), analog-flavor EQ (`TDR VOS SlickEQ`), FET 1176 & Opto LA-2A vocal/drum compressors (`Analog Obsession FETISH`, `LALA`, `Klanghelm MJUC jr.`, `TDR Molotok`), SSL-style bus glue (`BUSTERse`, `TDR Kotelnikov`), transient shaping (`Auburn Sounds Couture`), tape/harmonic saturation (`CHOW Tape`, `Klanghelm IVGI`), hard/soft clipping (`Venn Free Clip 2`, `Kazrog KClip Zero`), pitch tightening (`Graillon Free`), parallel multiband sheen (`Xfer OTT`), plate/ambient reverb & stereo delay (`Valhalla Supermassive`, `FreqEcho`, `Dragonfly Reverb`), transparent limiter & metering (`LoudMax`, `Voxengo SPAN`, `Youlean Loudness Meter 2`).
3. **`03_AmpSim_Chitarra_Basso`**: Neural/AI amp capture (`Neural Amp Modeler`, `IK TONEX CS`), modern high-gain rock/easycore amps (`ML Sound Lab Amped Roots Free`, `Ignite Emissary + NadIR`), modular overdrive/distortion pedals (`ChowDSP BYOD`), and SansAmp-style bass grit (`TSE BOD`).

## Quick Signal-Chain Principles
For exact frequency ranges, ratios, and freeware mappings per instrument, read [references/signal_chains.md](./references/signal_chains.md).

1. **Mix-Prep First**: Always emphasize manual vocal clip-gain and tom bleed editing before heavy compression.
2. **Drums**: Blend live/programmed punch, HPF/LPF aggressively to clear mud, add a parallel 1176 "Smash Bus" (20:1 / All-Buttons-In, fast attack/release), SSL bus glue (30 ms attack, 2–3 dB GR), tape saturation, and soft/hard clipping on snare/bus.
3. **Bass (Bi-Amp / Split-Signal)**: Duplicate DI into Clean Sub (LPF 120–250 Hz, mono, heavily compressed) + Dirty Grit (HPF ~150 Hz, SansAmp/TSE BOD or NAM bass amp). Carve a narrow notch for the kick fundamental (60–90 Hz) and lightly sidechain to the kick.
4. **Wall of Guitars**: Double- or quad-tracked hard-panned L/R; HPF 70–80 Hz, LPF 10–12 kHz; control harsh 2–3 kHz pick attack dynamically (`TDR Nova`) so vocals cut through.
5. **Vocals (Serial Compression)**: HPF 80–100 Hz → De-ess / dynamic cut 2.5–4 kHz → **Stage 1 FET 1176** (4:1–8:1, 3–6 dB GR on peaks) → **Stage 2 Optical LA-2A** (3–5 dB smooth leveling) → Air shelf >10 kHz → subtle harmonic saturation → short plate + 1/8 or dotted-1/8 stereo delay. High-pass gang/backing vocals above 300 Hz and pan wide.

## Validation Checklist When Updating the Catalog
- Does the new plugin fill a real gap in one of the 3 macro-areas above?
- Does its `poppunk_usage_guide` explain *concrete settings* (HPF/LPF, ratio, target GR, or role in the chain) rather than generic marketing text?
- If referenced in `POPPUNK_PLAYBOOK`, verify the exact `plugin_id` exists in `catalog_seed.py`.
