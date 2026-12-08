---
name: logic-chain-guitar-lead
description: >-
  Use this skill whenever the user asks for a Logic Pro preset, signal chain,
  or FX routing for Pop Punk / Alternative Rock / Emo Punk Lead Guitars,
  Octave Hooks, Melodic Solos, or Clean Emo Arpeggios using BYOD, NAM, Boogex,
  MJUC jr., TAL-Chorus-LX, TAL-Reverb-4, Valhalla FreqEcho, Panagement 2,
  TDR Nova, and Logic Pro Stock plugins.
---

# Logic Pro Chain Generator — Chitarre Lead & Clean Pop Punk (Cat. D)

Genera su richiesta un preset completo per **Chitarre Lead & Clean Pop Punk** in **Logic Pro (macOS Apple Silicon AU)**: **Octave/Hook Lead (`D1`)**, **Melodic High-Gain Solo (`D2`)**, o **Emo Clean Arpeggio (`D3`)**, completo di Primary (`NAM`), Fallback pronto subito (`Logic Amp Designer / Boogex`), **`GTR_LEAD_BUS`** e **Aux FX sincronizzati al BPM**.

## 1. Fonti di Riferimento da Consultare
- Preset e parametri completi: [presets/D_guitar_lead_poppunk/chains.json](../../../presets/D_guitar_lead_poppunk/chains.json)
- Scheda leggibile: [presets/D_guitar_lead_poppunk/PRESETS_GUITAR_LEAD.md](../../../presets/D_guitar_lead_poppunk/PRESETS_GUITAR_LEAD.md)
- Tassonomia, controlli reali e tabella BPM→ms: [presets/TAXONOMY_AND_SETTINGS_GUIDE.md](../../../presets/TAXONOMY_AND_SETTINGS_GUIDE.md)
- Preset XML copy-paste `TDR Nova` Bus: `presets/open_format/tdr_nova/D_guitar_lead_bus.xml`

## 2. Regole Tecniche Non Negoziabili per Lead & Clean
1. **Parco Plugin Autorizzato**: usa ESCLUSIVAMENTE i 24 plugin scaricati + Stock Logic Pro (cita `Valhalla Supermassive` o `Ignite Emissary` solo come *Upgrade Opzionale Tier B*).
2. **Primary + Fallback Obbligatori**: indica sempre sia il rig `NAM` (con profili/IR consigliati su TONE3000) sia il fallback immediato su `Logic Amp Designer` (`Modern British / Studio Combo / Large Black Panel Combo`) o `Voxengo Boogex`.
3. **Separazione dal Muro Ritmico**:
   - Usa un voicing/IR **diverso** dalle chitarre ritmiche (es. Greenback / Vox / Mark IV + Ribbon 121).
   - Imposta HPF più alto (`120–160 Hz`) rispetto alle ritmiche (`80 Hz`).
   - Su `D2` (Solo): **niente Noise Gate duro** (taglia il vibrato!); automatizza `GTR_RHYTHM_BUS` a `-1.5 dB` durante l'assolo e usa sidechain ducking (`3–4 dB`) sul Delay Aux.
   - Su `D3` (Clean Emo): lascia aperto l'LPF (`12–15 kHz`), usa `TAL-Chorus-LX` (`Wet 25–45%`), `Auburn Panagement 2` (solo controlli Free: `Pan`/`Far`/`Width <= 115%`, mai Binaural Delay/PGMT-400!) e `Valhalla FreqEcho` (`Shift` tra `-0.8` e `+1.2 Hz`, mai > 2 Hz!).
   - Verifica sempre `Voxengo Correlometer >= +0.30` dopo chorus/widening.

## 3. Procedura di Generazione su Misura
1. **Estrai o inferisci dalla richiesta:**
   - **Variante**: `D1_octave_hook_lead` (*ottave/riff ritornello*), `D2_melodic_highgain_solo` (*assolo cantabile*), o `D3_emo_clean_arpeggio` (*intro/bridge clean con chorus/delay*).
   - **BPM del brano** (default `170 BPM` se omesso).
   - **Presenza della Voce**: se la lead suona *sotto* la voce Lead, attiva il dip dinamico sidechain su `TDR Nova` del `GTR_LEAD_BUS` (`2.5–3.5 kHz`, `-2/-3 dB GR`) e valuta double-tracking ottave a `65% L/R` invece di Center.
2. **Calcola esattamente i tempi in ms dal BPM:**
   - `1/8` = $30000 / \text{BPM}$ ms (`AUX_D1_SLAP_1_8`)
   - `1/8 Dotted` = $45000 / \text{BPM}$ ms e `1/4` = $60000 / \text{BPM}$ ms (`AUX_D2_DOTTED_DELAY` e `AUX_D4_ATMOS_ECHO`)
   - `Plate Pre-Delay`: `25–35 ms` (`AUX_D3_GTR_PLATE`).

## 4. Formato di Output Obbligatorio (Italiano + Termini Audio in Inglese)
1. **Architettura, Panning & Tempi BPM calcolati**.
2. **Chain Traccia Lead/Clean (`S0` → `S6`) — Primary (`BYOD + NAM`) + Fallback (`Amp Designer / Boogex`)** con tag `[FIXED / SOURCE_DEPENDENT / TASTE]`.
3. **Chain `GTR_LEAD_BUS` + Blocco XML Copy-Paste `TDR Nova`**.
4. **Aux Sends dedicati** (`100% Wet`, HPF/LPF, ducking su Delay).
5. **Troubleshooting Mirato + Salvataggio `.cst` / `.patch`**.

## 5. Checklist di Auto-Verifica
- [ ] Presenti sia Primary (`NAM`) sia Fallback (`Amp Designer / Boogex`).
- [ ] Tutti i tempi Delay/Echo calcolati esattamente dal BPM richiesto.
- [ ] `Panagement 2` limitato ai soli controlli Free e abbinato a controllo `Correlometer`.
- [ ] Zero plugin non scaricati o demo.
