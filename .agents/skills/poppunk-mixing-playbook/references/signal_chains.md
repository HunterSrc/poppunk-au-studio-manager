# Verified Pop Punk / Easycore Signal Chains & Freeware Mapping

Detailed reference for `poppunk-mixing-playbook`. All settings are verified starting points for Alternative Rock, Pop Punk, Easycore, and Emo Punk mixes in Logic Pro.

## 1. Drums
- **Filtering**:
  - Kick: HPF 20–30 Hz; LPF top kick 10–12 kHz.
  - Snare Top: HPF 80–100 Hz; scoop boxy 400–600 Hz if needed.
  - Toms: HPF 100–120 Hz; manually silence bleed between hits.
  - Overheads: HPF 100 Hz (natural) up to 300–400 Hz (sample-heavy Easycore); gentle LPF 16–18 kHz.
- **Parallel Smash Bus**: Route Kick + Snare + Toms to aux → FET 1176 (`Analog Obsession FETISH`) at 20:1 / All-Buttons-In, fastest attack & fastest release → blend at -20 dB to -15 dB under main drum bus.
- **Drum Bus**: SSL G-Bus (`Analog Obsession BUSTERse`) 30 ms attack, auto release, 2–3 dB GR → Tape saturation (`CHOW Tape Model`) → Soft/Hard clipper (`Venn Free Clip 2` or `Kazrog KClip Zero`) to shave snare peaks cleanly.
- **Transient Bite**: `Auburn Sounds Couture (Free)` on close kick/snare mics.

## 2. Bass Guitar (Split-Signal Bi-Amp)
- **Low Track (Sub Anchor)**: LPF 120–250 Hz, strictly mono, heavy transparent/opto compression (`Analog Obsession LALA` or `Klanghelm MJUC jr.`).
- **High Track (Clank & Grit)**: HPF ~150 Hz → `TSE BOD` (SansAmp Bass Driver DI emulation) and/or `Neural Amp Modeler (NAM)` bass rig capture.
- **Combined Bass Bus**: Narrow EQ notch at kick fundamental (60–90 Hz) + light dynamic sidechain ducking from kick (`TDR Nova`).

## 3. Guitars (Wall of Sound)
- **Tracking**: Double-tracked (or quad-tracked) rhythm guitars hard-panned 100% L/R.
- **Amp & Cab**: `Neural Amp Modeler (NAM)` (5150 / Mesa Dual Rectifier / Marshall JCM800 captures from TONE3000/ToneHunt), `IK TONEX CS`, `ML Sound Lab Amped Roots Free`, or `Ignite Amps Emissary + NadIR`. Optional overdrive boost before amp via `ChowDSP BYOD`.
- **EQ & Dynamic Control**:
  - Steep HPF at 70–80 Hz; LPF at 10–12 kHz to tame digital fizz.
  - Subtle cut at 400–600 Hz if muddy.
  - Dynamic EQ (`TDR Nova`) around 2–3 kHz to keep pick harshness from masking lead vocals.

## 4. Vocals (Lead & Gang Vocals)
- **Prep**: Manual clip-gain word-by-word before inserts + subtle pitch tightening (`Auburn Sounds Graillon Free`).
- **Lead Chain**:
  1. HPF 80–100 Hz + De-ess / dynamic control 2.5–4 kHz (`TDR Nova`).
  2. **Serial Comp 1 (Peaks)**: FET 1176 (`Analog Obsession FETISH`), 4:1–8:1, medium-fast attack, fast-medium release, 3–6 dB GR.
  3. **Serial Comp 2 (Glue)**: Optical LA-2A (`Analog Obsession LALA` or `Klanghelm MJUC jr.`), 3–5 dB smooth GR.
  4. **Tone & Sheen**: Air shelf >10 kHz (`TDR VOS SlickEQ`), subtle harmonic grit (`Klanghelm IVGI`), optional parallel `Xfer OTT` (5–15% wet) for ultra-modern NASKA / All Time Low brightness.
  5. **Space (Sends)**: Short plate (`Dragonfly Reverb`) + stereo 1/8 or dotted-1/8 delay (`Valhalla Supermassive` / `Valhalla FreqEcho`) with HPF/LPF on return.
- **Doubles, Harmonies & Gang Vocals**: Aggressive HPF >300 Hz, wider stereo spread, pushed slightly behind the center lead.

## 5. Mix Bus & Loudness Check
- Subtle glue: `Analog Obsession BUSTERse` or `TDR Kotelnikov` (1–2 dB GR, slow attack).
- Clipping + Brickwall: `Venn Free Clip 2` / `Kazrog KClip Zero` → `LoudMax`.
- Metering: `Voxengo SPAN` (spectrum & phase correlation) + `Youlean Loudness Meter 2 Free` (integrated LUFS).
