# 📋 Guida Import Preset Open-Format (`TDR Nova` XML Clipboard)

In questa cartella trovi **12 preset testuali nativi XML** pronti da incollare direttamente in **TDR Nova** dentro Logic Pro su macOS.

## Come Importare un Preset in `TDR Nova` su Mac (10 secondi)
1. Apri uno dei file `.xml` in `presets/open_format/tdr_nova/` (es. con TextEdit, VS Code o `pbcopy < file.xml` da Terminale).
2. Copia l'intera stringa `<TDRNova ... />` negli appunti (`⌘C`).
3. In Logic Pro, apri la finestra di **`TDR Nova`**.
4. Clicca sul menu preset in alto (oppure fai clic destro sullo sfondo dell'interfaccia di TDR Nova) → seleziona **`Paste State`** *(oppure premi `⌘V` con la finestra del plugin attiva)*.
5. **Taratura `[SOURCE_DEPENDENT]` obbligatoria:** dopo aver incollato lo stato, regola SOLO le manopole **`THRESHOLD`** delle bande dinamiche attive guardando il meter `GR` indicato nella scheda della tua categoria (es. `-3/-5 dB` sui palm mute per `C_guitar_rhythm_bus.xml`, `-3/-5 dB` sugli acuti per le voci).
6. *(Opzionale per `C_guitar_rhythm_bus.xml` e `D_guitar_lead_bus.xml`):* se vuoi il ducking automatico sulla voce, seleziona la traccia `VOX LEAD` nel menu **Side Chain** in alto a destra nella finestra di Logic Pro, poi attiva **`Ext SC`** dentro TDR Nova.

## Mappa dei 12 File XML Verificati
| File XML | Uso nella Libreria |
| :--- | :--- |
| `tdr_nova/A1_vocal_clean_classic.xml` | Voce Clean Classic Organic (Blink-182 / Finley) |
| `tdr_nova/A2_vocal_clean_modern.xml` | Voce Clean Modern Punchy (All Time Low / Neck Deep) |
| `tdr_nova/A3_vocal_clean_hypermodern.xml` | Voce Clean Hyper-Modern Bright (NASKA / Wel) |
| `tdr_nova/B1_vocal_dirty_raspy.xml` | Voce Sporca Controlled Raspy Grit |
| `tdr_nova/B2_vocal_dirty_shout.xml` | Voce Sporca Raw Punk Shout |
| `tdr_nova/B3_vocal_dirty_scream.xml` | Voce Sporca Easycore Screamed (clamp 1–3.5 kHz) |
| `tdr_nova/C_guitar_rhythm_bus.xml` | `GTR_RHYTHM_BUS` — Palm-Mute Tamer + Vocal Pocket + Fizz Guard |
| `tdr_nova/D_guitar_lead_bus.xml` | `GTR_LEAD_BUS` — Vocal Priority Pocket |
| `tdr_nova/E_drums_snare_cleanup.xml` | `DRUM 02 SNARE` — HPF + Dynamic Boxiness/Ring Cleanup |
| `tdr_nova/E_drums_overheads_tamer.xml` | `DRUM 04 OVERHEADS` — Dynamic Cymbal Icepick Tamer |
| `tdr_nova/E_drums_bus_master.xml` | `DRUM_BUS_MASTER` — Dynamic Low-Mid & Crash Polish |
| `tdr_nova/E2_drums_stereo_kit.xml` | `E2 STEREO KIT` — 4-Band Dynamic Kit Sculpt |

> [!NOTE]
> **Perché non sono inclusi file `.byod` o XML per `TDR Molotok` / `TDR Kotelnikov`?**
> I preset `.byod` di Chowdhury BYOD usano una gerarchia XML `<proc_chain>` interna che varia tra build di versione e `TDR Molotok` / `TDR Kotelnikov` Standard non pubblicano un dizionario ufficiale pubblico completo di tutti gli attributi XML. Per garantire **zero file corrotti o incompatibili**, i loro setting sono documentati con i nomi reali delle manopole nei file JSON e Markdown di ciascuna categoria (da impostare in 30 secondi e salvare una sola volta nel `.cst`/`.patch` di Logic Pro).
