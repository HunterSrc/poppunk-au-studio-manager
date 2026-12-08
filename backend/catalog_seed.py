"""Curated macOS Apple Silicon AU freeware catalog and Pop-Punk/Easycore Playbook."""

from __future__ import annotations

from backend.models import (
    DownloadSourceType,
    PlaybookResponse,
    PlaybookSection,
    PlaybookSignalStep,
    PluginCategory,
    PluginRecord,
    PluginTier,
)


def get_seed_plugins() -> list[PluginRecord]:
    """Return the curated catalog of 28 permanent freeware macOS AU plugins."""
    return [
        # =====================================================================
        # 01_Produzione — Synths, Vocal Pitch, Transients, Creative FX
        # =====================================================================
        PluginRecord(
            id="surge-xt",
            name="Surge XT",
            vendor="Surge Synth Team",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Synthesizer",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.GITHUB_RELEASE.value,
            download_url="https://github.com/surge-synthesizer/surge/releases",
            github_repo="surge-synthesizer/surge",
            github_asset_pattern=r"macOS.*\.dmg$",
            official_page_url="https://surge-synthesizer.github.io/",
            docs_url="https://surge-synthesizer.github.io/manual-xt/",
            au_component_names=["Surge XT.component", "Surge XT Effects.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar", "KVR Audio"],
            apple_silicon_native=True,
            license_type="GPL-3.0 Freeware",
            install_guide_mac=(
                "1. Apri il file .dmg scaricato.\n"
                "2. Avvia il pacchetto .pkg incluso e completa l'installazione.\n"
                "3. I componenti AU vengono copiati in /Library/Audio/Plug-Ins/Components/.\n"
                "4. Riavvia Logic Pro o Ableton Live per la scansione Audio Unit."
            ),
            poppunk_usage_guide=(
                "Perfetto per pad easycore stile All Time Low / Neck Deep, synth lead "
                "ottave negli intro e sub-drop nei breakdown. Usa l'oscillatore Wavetable "
                "con un filo di chorus integrato per riempire i ritornelli senza impastare le chitarre."
            ),
            tags=["synth", "wavetable", "easycore", "lead", "pad", "apple-silicon"],
        ),
        PluginRecord(
            id="auburn-graillon",
            name="Auburn Sounds Graillon 2",
            vendor="Auburn Sounds",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Vocal Pitch & Doubler",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.auburnsounds.com/downloads/Graillon-FREE-2.5.zip",
            official_page_url="https://www.auburnsounds.com/products/Graillon.html",
            docs_url="https://www.auburnsounds.com/products/Graillon.html",
            au_component_names=["Graillon 2.component"],
            review_sources=["Bedroom Producers Blog", "AudioNewsRoom"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai lo .zip e apri la cartella macOS.\n"
                "2. Esegui il file .pkg (oppure copia manualmente Graillon 2.component in "
                "/Library/Audio/Plug-Ins/Components/).\n"
                "3. Se macOS mostra avviso Gatekeeper, apri Impostazioni > Privacy e Sicurezza > Consenti comunque."
            ),
            poppunk_usage_guide=(
                "Correzione pitch trasparente o effetto pop-punk moderno su cori e armonie "
                "(stile NASKA / Machine Gun Kelly / Neck Deep). Imposta Smooth ~15ms per "
                "mantenere naturalezza sulla lead vocal."
            ),
            tags=["vocals", "pitch", "autotune", "doubler", "pop-punk"],
        ),
        PluginRecord(
            id="auburn-couture",
            name="Auburn Sounds Couture",
            vendor="Auburn Sounds",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Transient Shaper",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.auburnsounds.com/downloads/Couture-FREE-1.10.zip",
            official_page_url="https://www.auburnsounds.com/products/Couture.html",
            docs_url="https://www.auburnsounds.com/products/Couture.html",
            au_component_names=["Couture.component"],
            review_sources=["Bedroom Producers Blog", "MusicTech"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai l'archivio .zip.\n"
                "2. Esegui l'installer .pkg macOS Universal (Apple Silicon nativo).\n"
                "3. Verifica Couture.component in /Library/Audio/Plug-Ins/Components/."
            ),
            poppunk_usage_guide=(
                "Transient shaper chirurgico per dare attacco e 'crack' a rullante e cassa "
                "pop-punk senza alzare il sustain dei piatti."
            ),
            tags=["drums", "transient", "snare", "kick", "punch"],
        ),
        PluginRecord(
            id="auburn-panagement",
            name="Auburn Sounds Panagement 2",
            vendor="Auburn Sounds",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Spatial & Stereo FX",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.auburnsounds.com/downloads/Panagement-FREE-2.8.zip",
            official_page_url="https://www.auburnsounds.com/products/Panagement.html",
            docs_url="https://www.auburnsounds.com/products/Panagement.html",
            au_component_names=["Panagement 2.component"],
            review_sources=["Bedroom Producers Blog", "KVR Audio"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai lo .zip e avvia il .pkg macOS.\n"
                "2. Riavvia la DAW per caricare Panagement 2 AU."
            ),
            poppunk_usage_guide=(
                "Ottimo per spingere indietro nel campo stereo chitarre clean, arpeggi emo "
                "e synth di transizione prima dei ritornelli esplosivi."
            ),
            tags=["spatial", "binaural", "stereo", "fx", "emo"],
        ),
        PluginRecord(
            id="tal-chorus-lx",
            name="TAL-Chorus-LX",
            vendor="TAL Software",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Chorus / Modulation",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://tal-software.com/downloads/plugins/TAL-Chorus-LX-installer_macos.zip",
            official_page_url="https://tal-software.com/products/tal-chorus-lx",
            docs_url="https://tal-software.com/products/tal-chorus-lx",
            au_component_names=["TAL-Chorus-LX.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai lo .zip e apri il .pkg macOS.\n"
                "2. Segui la procedura guidata (include supporto Apple Silicon nativo)."
            ),
            poppunk_usage_guide=(
                "Il leggendario chorus Juno-60 in versione 1-click. Usalo su chitarre clean "
                "arpeggiate (stile Blink-182 / Finley) o sui synth pad easycore."
            ),
            tags=["chorus", "juno", "clean-guitar", "synth", "modulation"],
        ),
        PluginRecord(
            id="tal-filter-2",
            name="TAL-Filter-2",
            vendor="TAL Software",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Synced Filter / Gate FX",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://tal-software.com/downloads/plugins/TAL-Filter-2-installer_macos.zip",
            official_page_url="https://tal-software.com/products/tal-filter",
            docs_url="https://tal-software.com/products/tal-filter",
            au_component_names=["TAL-Filter-2.component"],
            review_sources=["Bedroom Producers Blog", "KVR Audio"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai lo .zip ed esegui il pacchetto .pkg.\n"
                "2. Riavvia Logic Pro / Ableton Live."
            ),
            poppunk_usage_guide=(
                "Filtro sincronizzato al BPM ideale per effetti 'telephone intro', "
                "trance-gate su synth easycore e sweep pre-ritornello."
            ),
            tags=["filter", "gate", "bpm-sync", "intro-fx", "easycore"],
        ),
        PluginRecord(
            id="valhalla-freqecho",
            name="Valhalla FreqEcho",
            vendor="Valhalla DSP",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Delay & Frequency Shifter",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://valhallaproduction.s3-us-west-2.amazonaws.com/freqecho/ValhallaFreqEchoOSX_1_2_8.dmg",
            official_page_url="https://valhalladsp.com/shop/delay/valhalla-freq-echo/",
            docs_url="https://valhalladsp.com/shop/delay/valhalla-freq-echo/",
            au_component_names=["ValhallaFreqEcho.component"],
            review_sources=["Sound On Sound", "MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Apri il .dmg scaricato ed esegui ValhallaFreqEchoOSX.pkg.\n"
                "2. Troverai il plugin sotto Audio Units > Valhalla DSP."
            ),
            poppunk_usage_guide=(
                "Delay analogico con frequency shifter per code psichedeliche su voci, "
                "chitarre lead nei bridge emo-punk e transizioni."
            ),
            tags=["delay", "echo", "fx", "valhalla", "bridge"],
        ),
        PluginRecord(
            id="valhalla-spacemodulator",
            name="Valhalla SpaceModulator",
            vendor="Valhalla DSP",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Flanger / Doubler",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://valhallaproduction.s3-us-west-2.amazonaws.com/spacemod/ValhallaSpaceModulatorOSX_1_2_8.dmg",
            official_page_url="https://valhalladsp.com/shop/modulation/valhalla-space-modulator/",
            docs_url="https://valhalladsp.com/shop/modulation/valhalla-space-modulator/",
            au_component_names=["ValhallaSpaceModulator.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Monta il .dmg ed esegui il .pkg incluso.\n"
                "2. Riavvia la DAW."
            ),
            poppunk_usage_guide=(
                "11 algoritmi di flanger/doubler: usa il modo Symphonic o Ensemble "
                "in parallelo sulle doppie voci o sulle chitarre clean."
            ),
            tags=["flanger", "doubler", "modulation", "valhalla"],
        ),
        PluginRecord(
            id="vital-synth",
            name="Vital (Free Edition)",
            vendor="Vital Audio",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Wavetable Synthesizer",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://vital.audio/#getvital",
            official_page_url="https://vital.audio/",
            docs_url="https://vital.audio/",
            au_component_names=["Vital.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog", "Sound On Sound"],
            apple_silicon_native=True,
            license_type="Freeware (Account gratuito richiesto)",
            install_guide_mac=(
                "1. Crea un account gratuito su vital.audio e scarica l'installer macOS (.dmg).\n"
                "2. Esegui il .pkg e accedi una sola volta al primo avvio del plugin."
            ),
            poppunk_usage_guide=(
                "Synth wavetable moderno per bass drop easycore, arp pop-punk e lead brillanti "
                "in stile Wel / All Time Low."
            ),
            tags=["synth", "wavetable", "bass-drop", "easycore"],
        ),
        PluginRecord(
            id="spitfire-labs",
            name="Spitfire Audio LABS",
            vendor="Spitfire Audio",
            category=PluginCategory.PRODUZIONE.value,
            subcategory="Sampled Instruments",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://labs.spitfireaudio.com/",
            official_page_url="https://labs.spitfireaudio.com/",
            docs_url="https://www.spitfireaudio.com/labs",
            au_component_names=["LABS.component"],
            review_sources=["Sound On Sound", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware (App Spitfire richiesta)",
            install_guide_mac=(
                "1. Scarica Spitfire Audio App dal portale ufficiale.\n"
                "2. Accedi con account gratuito e installa Soft Piano, Strings e Drums."
            ),
            poppunk_usage_guide=(
                "Soft Piano e Strings sono imbattibili per intro emo-punk intime "
                "prima dell'ingresso di batteria e muri di chitarre."
            ),
            tags=["piano", "strings", "emo", "intro", "sampled"],
        ),

        # =====================================================================
        # 02_Mixaggio — EQ, Compression, Saturation, Metering, Reverb
        # =====================================================================
        PluginRecord(
            id="dragonfly-reverb",
            name="Dragonfly Reverb",
            vendor="Michael Willis",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Reverb Suite",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.GITHUB_RELEASE.value,
            download_url="https://github.com/michaelwillis/dragonfly-reverb/releases",
            github_repo="michaelwillis/dragonfly-reverb",
            github_asset_pattern=r"macos-universal\.dmg$",
            official_page_url="https://michaelwillis.github.io/dragonfly-reverb/",
            docs_url="https://michaelwillis.github.io/dragonfly-reverb/manual.html",
            au_component_names=[
                "DragonflyHallReverb.component",
                "DragonflyPlateReverb.component",
                "DragonflyRoomReverb.component",
                "DragonflyEarlyReflections.component",
            ],
            review_sources=["Bedroom Producers Blog", "KVR Audio"],
            apple_silicon_native=True,
            license_type="GPL-3.0 Freeware",
            install_guide_mac=(
                "1. Apri dragonfly-reverb-*-macos-universal.dmg.\n"
                "2. Copia i file .component in /Library/Audio/Plug-Ins/Components/.\n"
                "3. Universal Binary nativo per Apple Silicon M1/M2/M3."
            ),
            poppunk_usage_guide=(
                "Suite completa: usa Dragonfly Plate sul rullante (decay ~1.1s, pre-delay 20ms) "
                "e Room per collante naturale sulla batteria."
            ),
            tags=["reverb", "plate", "room", "hall", "snare", "apple-silicon"],
        ),
        PluginRecord(
            id="tal-reverb-4",
            name="TAL-Reverb-4",
            vendor="TAL Software",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Plate Reverb",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://tal-software.com/downloads/plugins/TAL-Reverb-4-installer_macos.zip",
            official_page_url="https://tal-software.com/products/tal-reverb-4",
            docs_url="https://tal-software.com/products/tal-reverb-4",
            au_component_names=["TAL-Reverb-4.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Estrai lo .zip e avvia il .pkg macOS.\n"
                "2. Riavvia la DAW per rilevare TAL-Reverb-4."
            ),
            poppunk_usage_guide=(
                "Riverbero plate vintage rapidissimo da impostare: ottimo su voci pop-punk "
                "con taglia-bassi integrato per non sporcare il mix."
            ),
            tags=["reverb", "plate", "vocals", "vintage"],
        ),
        PluginRecord(
            id="voxengo-span",
            name="Voxengo SPAN",
            vendor="Voxengo",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Spectrum Analyzer",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.voxengo.com/files/VoxengoSPAN_324_Mac_AU_AAX_VST_setup.dmg",
            official_page_url="https://www.voxengo.com/product/span/",
            docs_url="https://www.voxengo.com/product/span/",
            au_component_names=["SPAN.component"],
            review_sources=["Sound On Sound", "MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Apri il .dmg scaricato.\n"
                "2. Copia SPAN.component dalla cartella AU in /Library/Audio/Plug-Ins/Components/."
            ),
            poppunk_usage_guide=(
                "Analizzatore di spettro standard da studio. Confronta la curva del tuo mix "
                "con reference di All Time Low / Neck Deep (controlla i 60-100Hz e i 3-5kHz)."
            ),
            tags=["metering", "spectrum", "analyzer", "mastering", "mixbus"],
        ),
        PluginRecord(
            id="voxengo-correlometer",
            name="Voxengo Correlometer",
            vendor="Voxengo",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Phase Correlation Meter",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.voxengo.com/files/VoxengoCorrelometer_19_Mac_AU_AAX_VST_setup.dmg",
            official_page_url="https://www.voxengo.com/product/correlometer/",
            docs_url="https://www.voxengo.com/product/correlometer/",
            au_component_names=["Correlometer.component"],
            review_sources=["Bedroom Producers Blog", "KVR Audio"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Apri il .dmg.\n"
                "2. Copia Correlometer.component in /Library/Audio/Plug-Ins/Components/."
            ),
            poppunk_usage_guide=(
                "Controlla la fase multibanda quando fai layering di due chitarre ritmiche "
                "L/R o bass split (sub + grit)."
            ),
            tags=["phase", "metering", "stereo", "guitars", "bass"],
        ),
        PluginRecord(
            id="voxengo-tubeamp",
            name="Voxengo Tube Amp",
            vendor="Voxengo",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Tube Saturation",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.voxengo.com/files/VoxengoTubeAmp_216_Mac_AU_AAX_VST_setup.dmg",
            official_page_url="https://www.voxengo.com/product/tubeamp/",
            docs_url="https://www.voxengo.com/product/tubeamp/",
            au_component_names=["Tube Amp.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Apri il .dmg.\n"
                "2. Copia Tube Amp.component in /Library/Audio/Plug-Ins/Components/."
            ),
            poppunk_usage_guide=(
                "Saturazione valvolare calda: ottima sul bus batteria parallelo o per "
                "scaldare una voce pop-punk troppo digitale."
            ),
            tags=["saturation", "tube", "warmth", "drums", "vocals"],
        ),
        PluginRecord(
            id="valhalla-supermassive",
            name="Valhalla Supermassive",
            vendor="Valhalla DSP",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Reverb & Delay",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://valhalladsp.com/shop/reverb/valhalla-supermassive/",
            official_page_url="https://valhalladsp.com/shop/reverb/valhalla-supermassive/",
            docs_url="https://valhalladsp.com/shop/reverb/valhalla-supermassive/",
            au_component_names=["ValhallaSupermassive.component"],
            review_sources=["Sound On Sound", "MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware (Download diretto da pagina ufficiale)",
            install_guide_mac=(
                "1. Apri la pagina ufficiale Valhalla Supermassive e clicca 'Download macOS'.\n"
                "2. Monta il .dmg ed esegui il .pkg (Apple Silicon nativo)."
            ),
            poppunk_usage_guide=(
                "Reverb/Delay spaziale incredibile per code epiche su chitarre clean, "
                "intro emo e throw delay sulle parole finali del ritornello."
            ),
            tags=["reverb", "delay", "ambient", "valhalla", "vocals"],
        ),
        PluginRecord(
            id="tdr-nova",
            name="TDR Nova",
            vendor="Tokyo Dawn Labs",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Dynamic Equalizer",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://www.tokyodawn.net/tdr-nova/",
            official_page_url="https://www.tokyodawn.net/tdr-nova/",
            docs_url="https://www.tokyodawn.net/tdr-nova/",
            au_component_names=["TDR Nova.component"],
            review_sources=["Sound On Sound", "MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica l'installer macOS dalla pagina ufficiale Tokyo Dawn Labs.\n"
                "2. Apri il .dmg ed esegui il .pkg (Universal Apple Silicon)."
            ),
            poppunk_usage_guide=(
                "EQ dinamico indispensabile! Usa una banda dinamica intorno a 200-350Hz "
                "sul bus chitarre per domare il palm-mute 'muddy' e una sui 3-4kHz sulle voci."
            ),
            tags=["eq", "dynamic-eq", "guitars", "vocals", "mixbus"],
        ),
        PluginRecord(
            id="tdr-kotelnikov",
            name="TDR Kotelnikov",
            vendor="Tokyo Dawn Labs",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Mastering / Bus Compressor",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://www.tokyodawn.net/tdr-kotelnikov/",
            official_page_url="https://www.tokyodawn.net/tdr-kotelnikov/",
            docs_url="https://www.tokyodawn.net/tdr-kotelnikov/",
            au_component_names=["TDR Kotelnikov.component"],
            review_sources=["Sound On Sound", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica il .dmg dalla pagina ufficiale TDR Kotelnikov.\n"
                "2. Installa il componente AU tramite il .pkg."
            ),
            poppunk_usage_guide=(
                "Bus compressor trasparentissimo per il Mix Bus: ratio 2:1, attack 10-30ms, "
                "1-2 dB di gain reduction per incollare batteria, basso e chitarre."
            ),
            tags=["compressor", "mixbus", "mastering", "glue"],
        ),
        PluginRecord(
            id="tdr-molotok",
            name="TDR Molotok",
            vendor="Tokyo Dawn Labs",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Character Compressor",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://www.tokyodawn.net/tdr-molotok/",
            official_page_url="https://www.tokyodawn.net/tdr-molotok/",
            docs_url="https://www.tokyodawn.net/tdr-molotok/",
            au_component_names=["TDR Molotok.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica l'installer macOS da tokyodawn.net/tdr-molotok/.\n"
                "2. Installa tramite .pkg."
            ),
            poppunk_usage_guide=(
                "Compressore aggressivo e colorato: perfetto su drum bus in parallelo, "
                "room mics e basso rock per aggiungere punch."
            ),
            tags=["compressor", "drums", "parallel", "punch"],
        ),
        PluginRecord(
            id="klanghelm-ivgi2",
            name="Klanghelm IVGI2",
            vendor="Klanghelm",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Saturation / Console Drive",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://klanghelm.com/contents/products/IVGI",
            official_page_url="https://klanghelm.com/contents/products/IVGI",
            docs_url="https://klanghelm.com/contents/products/IVGI",
            au_component_names=["IVGI2.component"],
            review_sources=["Bedroom Producers Blog", "Sound On Sound"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica il pacchetto macOS dalla pagina ufficiale Klanghelm IVGI2.\n"
                "2. Esegui il .pkg (nativo Apple Silicon)."
            ),
            poppunk_usage_guide=(
                "Saturazione analogica con controllo Asymmetry: ottima su Mix Bus (drive lieve) "
                "o sul basso per farlo bucare sugli speaker piccoli."
            ),
            tags=["saturation", "console", "bass", "mixbus"],
        ),
        PluginRecord(
            id="klanghelm-mjucjr",
            name="Klanghelm MJUC jr.",
            vendor="Klanghelm",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Variable-Mu Compressor",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://klanghelm.com/contents/products/MJUCjr",
            official_page_url="https://klanghelm.com/contents/products/MJUCjr",
            docs_url="https://klanghelm.com/contents/products/MJUCjr",
            au_component_names=["MJUCjr.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica il pacchetto macOS dalla pagina ufficiale Klanghelm MJUC jr.\n"
                "2. Esegui il .pkg."
            ),
            poppunk_usage_guide=(
                "Compressore valvolare stile Variable-Mu: fenomenale sulle voci pop-punk "
                "prima di un compressore FET veloce per tenere la voce sempre in faccia."
            ),
            tags=["compressor", "vocals", "tube", "varimu"],
        ),
        PluginRecord(
            id="youlean-loudness-meter",
            name="Youlean Loudness Meter 2",
            vendor="Youlean",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="LUFS & True Peak Meter",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://youlean.co/youlean-loudness-meter/",
            official_page_url="https://youlean.co/youlean-loudness-meter/",
            docs_url="https://youlean.co/youlean-loudness-meter/",
            au_component_names=["Youlean Loudness Meter 2.component"],
            review_sources=["Sound On Sound", "MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Scarica l'installer macOS dal sito ufficiale youlean.co.\n"
                "2. Esegui il .pkg (Universal Apple Silicon)."
            ),
            poppunk_usage_guide=(
                "Inseriscilo come ultimissimo plugin sul Master: punta a -9 / -8 LUFS integrati "
                "con True Peak massimo -1.0 dBTP per i ritornelli pop-punk."
            ),
            tags=["lufs", "metering", "mastering", "true-peak"],
        ),
        PluginRecord(
            id="xfer-ott",
            name="Xfer Records OTT",
            vendor="Xfer Records",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="Multiband Upward/Downward Compressor",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://xferrecords.com/freeware",
            official_page_url="https://xferrecords.com/freeware",
            docs_url="https://xferrecords.com/freeware",
            au_component_names=["OTT.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Vai su xferrecords.com/freeware e scarica OTT per macOS.\n"
                "2. Esegui il .pkg."
            ),
            poppunk_usage_guide=(
                "Arma segreta easycore/pop-punk moderno! Usalo al 10-20% di Depth su "
                "lead vocals, synth o drum room per presenza e brillantezza estrema."
            ),
            tags=["multiband", "ott", "easycore", "vocals", "presence"],
        ),
        PluginRecord(
            id="kilohearts-essentials",
            name="Kilohearts Essentials",
            vendor="Kilohearts",
            category=PluginCategory.MIXAGGIO.value,
            subcategory="30+ Mixing FX Bundle",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://kilohearts.com/products/kilohearts_essentials",
            official_page_url="https://kilohearts.com/products/kilohearts_essentials",
            docs_url="https://kilohearts.com/docs",
            au_component_names=["kHs Limiter.component", "kHs Chorus.component", "kHs Compressor.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware (Installer Kilohearts)",
            install_guide_mac=(
                "1. Scarica il Kilohearts Installer macOS dal sito ufficiale.\n"
                "2. Seleziona 'Kilohearts Essentials' (gratuito) e installa i componenti AU."
            ),
            poppunk_usage_guide=(
                "Oltre 30 utility leggere (Transient Shaper, Limiter, Haas, Pitch Shifter) "
                "perfette per micro-ritocchi rapidi su ogni traccia."
            ),
            tags=["bundle", "utility", "limiter", "haas", "apple-silicon"],
        ),

        # =====================================================================
        # 03_AmpSim_Chitarra_Basso — Amp Sims, IR Loaders, Pedals
        # =====================================================================
        PluginRecord(
            id="neural-amp-modeler",
            name="Neural Amp Modeler (NAM)",
            vendor="Steven Atkinson",
            category=PluginCategory.AMPSIM.value,
            subcategory="Neural Amp & Pedal Profiler",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.GITHUB_RELEASE.value,
            download_url="https://github.com/sdatkinson/NeuralAmpModelerPlugin/releases",
            github_repo="sdatkinson/NeuralAmpModelerPlugin",
            github_asset_pattern=r"mac\.dmg$",
            official_page_url="https://www.neuralampmodeler.com/",
            docs_url="https://github.com/sdatkinson/NeuralAmpModelerPlugin",
            au_component_names=["NeuralAmpModeler.component"],
            review_sources=["Guitar World", "Bedroom Producers Blog", "Premier Guitar"],
            apple_silicon_native=True,
            license_type="MIT Freeware",
            install_guide_mac=(
                "1. Apri il .dmg scaricato da GitHub Releases.\n"
                "2. Esegui il .pkg incluso per installare NeuralAmpModeler.component (Apple Silicon nativo)."
            ),
            poppunk_usage_guide=(
                "Il re dei guitar tone gratuiti! Carica catture ToneHunt di Mesa Dual Rectifier, "
                "Marshall JCM800, 5150 III o Ampeg SVT per basso, più un IR Mesa 4x12 V30."
            ),
            tags=["amp-sim", "guitar", "bass", "neural", "rectifier", "5150"],
        ),
        PluginRecord(
            id="chow-byod",
            name="Chowdhury DSP BYOD",
            vendor="Chowdhury DSP",
            category=PluginCategory.AMPSIM.value,
            subcategory="Modular Distortion & Pedalboard",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.GITHUB_RELEASE.value,
            download_url="https://github.com/Chowdhury-DSP/BYOD/releases",
            github_repo="Chowdhury-DSP/BYOD",
            github_asset_pattern=r"Mac.*\.dmg$",
            official_page_url="https://chowdsp.com/products.html#byod",
            docs_url="https://github.com/Chowdhury-DSP/BYOD",
            au_component_names=["BYOD.component"],
            review_sources=["Bedroom Producers Blog", "KVR Audio"],
            apple_silicon_native=True,
            license_type="GPL-3.0 Freeware",
            install_guide_mac=(
                "1. Apri BYOD-Mac-*.dmg.\n"
                "2. Esegui il .pkg macOS (Universal Apple Silicon)."
            ),
            poppunk_usage_guide=(
                "Build Your Own Distortion: ideale per creare un Tube Screamer davanti a NAM "
                "oppure il canale 'grit' distorto del basso pop-punk (stile SansAmp / Darkglass)."
            ),
            tags=["distortion", "overdrive", "bass-grit", "pedalboard", "guitar"],
        ),
        PluginRecord(
            id="voxengo-boogex",
            name="Voxengo Boogex",
            vendor="Voxengo",
            category=PluginCategory.AMPSIM.value,
            subcategory="Guitar Amp & Cabinet IR Loader",
            tier=PluginTier.DIRECT.value,
            download_source_type=DownloadSourceType.DIRECT_URL.value,
            download_url="https://www.voxengo.com/files/VoxengoBoogex_38_Mac_AU_AAX_VST_setup.dmg",
            official_page_url="https://www.voxengo.com/product/boogex/",
            docs_url="https://www.voxengo.com/product/boogex/",
            au_component_names=["Boogex.component"],
            review_sources=["Bedroom Producers Blog", "MusicRadar"],
            apple_silicon_native=True,
            license_type="Freeware",
            install_guide_mac=(
                "1. Apri il .dmg.\n"
                "2. Copia Boogex.component in /Library/Audio/Plug-Ins/Components/."
            ),
            poppunk_usage_guide=(
                "Amp sim + convolver IR a bassa latenza: usalo anche solo come IR loader "
                "dopo un altro preamp oppure per crunch punk rock immediati."
            ),
            tags=["amp-sim", "ir-loader", "cabinet", "guitar"],
        ),
        PluginRecord(
            id="ignite-emissary",
            name="Ignite Amps Emissary + NadIR",
            vendor="STL Tones / Ignite Amps",
            category=PluginCategory.AMPSIM.value,
            subcategory="High-Gain Amp & Dual IR Loader",
            tier=PluginTier.ACCOUNT.value,
            download_source_type=DownloadSourceType.ACCOUNT_PORTAL.value,
            download_url="https://www.stltones.com/products/stl-ignite-emissary-plug-in-bundle",
            official_page_url="https://www.stltones.com/products/stl-ignite-emissary-plug-in-bundle",
            docs_url="https://www.stltones.com/products/stl-ignite-emissary-plug-in-bundle",
            au_component_names=["Emissary.component", "NadIR.component"],
            review_sources=["MusicRadar", "Bedroom Producers Blog", "Premier Guitar"],
            apple_silicon_native=True,
            license_type="Freeware (Checkout gratuito STL Tones)",
            install_guide_mac=(
                "1. Aggiungi il bundle gratuito al carrello su stltones.com (0 EUR).\n"
                "2. Scarica l'installer macOS dal tuo account ed esegui il .pkg."
            ),
            poppunk_usage_guide=(
                "Bundle storico per chitarre high-gain easycore/pop-punk! Usa il canale Lead "
                "con NadIR in dual-cabinet (Mesa V30 + Marshall G12T-75) per muri di chitarre."
            ),
            tags=["amp-sim", "high-gain", "ir-loader", "easycore", "guitars"],
        ),
    ]


POPPUNK_PLAYBOOK = PlaybookResponse(
    title="Pop-Punk / Easycore / Emo-Punk Production Playbook",
    references=[
        "All Time Low",
        "Neck Deep",
        "Wel",
        "Finley",
        "NASKA",
    ],
    sections=[
        PlaybookSection(
            id="drums",
            title="Drums (Punch & Crack)",
            icon="🥁",
            summary=(
                "Batteria frontale, rullante con attacco secco e room controllata per "
                "tenere botta sui BPM veloci (165-190 BPM)."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Transient Attack (Kick & Snare)",
                    plugin_ids=["auburn-couture"],
                    tip="Aggiungi +15/+25% di Attack su Couture su cassa e rullante per bucare il muro di chitarre.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="Parallel Drum Crush",
                    plugin_ids=["tdr-molotok", "voxengo-tubeamp"],
                    tip="Invia cassa, rullante e room a un bus parallelo compresso forte con TDR Molotok + saturazione valvolare.",
                ),
                PlaybookSignalStep(
                    step=3,
                    role="Snare Plate Reverb",
                    plugin_ids=["dragonfly-reverb"],
                    tip="Usa Dragonfly Plate con pre-delay 20-25ms e decay ~1.0s con taglio sotto i 250Hz.",
                ),
            ],
        ),
        PlaybookSection(
            id="bass",
            title="Bass Split (Sub + Pick Grit)",
            icon="🎸",
            summary=(
                "Tecnica classica pop-punk: dividi il basso in due tracce (Sub pulita sotto 150Hz "
                "e Grit distorta sopra 150Hz) per suonare grosso sia su casse grandi che su smartphone."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Low-End Foundation (< 150Hz)",
                    plugin_ids=["tdr-nova", "klanghelm-ivgi2"],
                    tip="Filtra sopra i 150Hz e comprimi in modo uniforme per tenere ferme le fondamentali.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="Pick Grit & Growl (> 150Hz)",
                    plugin_ids=["chow-byod", "neural-amp-modeler"],
                    tip="Taglia sotto i 150Hz e aggiungi overdrive con BYOD o una cattura SansAmp/SVT su NAM.",
                ),
                PlaybookSignalStep(
                    step=3,
                    role="Phase Check",
                    plugin_ids=["voxengo-correlometer"],
                    tip="Verifica con Correlometer che Sub e Grit siano in fase nella zona di crossover.",
                ),
            ],
        ),
        PlaybookSection(
            id="guitars",
            title="Wall of Guitars (Quad / Double Tracking)",
            icon="⚡",
            summary=(
                "Chitarre ritmiche pannate 100% L e 100% R con gain moderato (meno gain = più definizione "
                "nei power chord veloci)."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Overdrive Boost (Tightness)",
                    plugin_ids=["chow-byod"],
                    tip="Overdrive stile Tube Screamer prima dell'ampli: Drive a 0, Level al massimo, Tone a ore 1.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="Amp & Cab Simulation",
                    plugin_ids=["neural-amp-modeler", "ignite-emissary", "voxengo-boogex"],
                    tip="Abbina Dual Rectifier / 5150 su NAM o Emissary a un IR 4x12 V30.",
                ),
                PlaybookSignalStep(
                    step=3,
                    role="Palm-Mute Mud Control",
                    plugin_ids=["tdr-nova"],
                    tip="Inserisci una banda dinamica su TDR Nova tra 180Hz e 320Hz sul bus chitarre per controllare i palm-mute.",
                ),
            ],
        ),
        PlaybookSection(
            id="vocals",
            title="Lead & Backing Vocals",
            icon="🎤",
            summary=(
                "Voce sempre in primo piano, brillante e compatta sopra i ritornelli esplosivi "
                "stile Neck Deep / NASKA."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Pitch Tightening",
                    plugin_ids=["auburn-graillon"],
                    tip="Correzione leggera sulla lead, più decisa su doppie e cori ottava alta.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="Serial Compression & Presence",
                    plugin_ids=["klanghelm-mjucjr", "xfer-ott"],
                    tip="MJUC jr. per livellare, seguito da OTT al 10-15% di Depth per aria e presenza.",
                ),
                PlaybookSignalStep(
                    step=3,
                    role="Space & Throw Delays",
                    plugin_ids=["tal-reverb-4", "valhalla-supermassive", "valhalla-freqecho"],
                    tip="Plate corto in send + automazione di delay sugli ultimi accenti di strofa.",
                ),
            ],
        ),
        PlaybookSection(
            id="synths",
            title="Synths, Clean Intro & Easycore FX",
            icon="🎹",
            summary=(
                "Arpeggi clean, synth ottava, bass drop e sweep per creare contrasto dinamico "
                "tra strofa emo e ritornello esplosivo."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Synth & Intro Instruments",
                    plugin_ids=["surge-xt", "vital-synth", "spitfire-labs"],
                    tip="Layera un pad di Surge XT o Vital sotto le chitarre del ritornello per un suono 'stadium'.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="80s Chorus & Synced Filter",
                    plugin_ids=["tal-chorus-lx", "tal-filter-2", "auburn-panagement"],
                    tip="Usa TAL-Chorus-LX sulle chitarre clean e TAL-Filter-2 per effetti radio nelle intro.",
                ),
            ],
        ),
        PlaybookSection(
            id="mixbus",
            title="Mix Bus & Loudness Check",
            icon="🎚️",
            summary=(
                "Collante analogico e controllo finale di spettro e LUFS per competere con "
                "le produzioni Pop-Punk moderne."
            ),
            signal_chain=[
                PlaybookSignalStep(
                    step=1,
                    role="Bus Glue Compression",
                    plugin_ids=["tdr-kotelnikov"],
                    tip="Ratio 2:1, attack 30ms, max 1.5-2 dB di gain reduction sui picchi di ritornello.",
                ),
                PlaybookSignalStep(
                    step=2,
                    role="Subtle Analog Warmth",
                    plugin_ids=["klanghelm-ivgi2"],
                    tip="Un tocco minimo di drive per arrotondare gli transienti digitali.",
                ),
                PlaybookSignalStep(
                    step=3,
                    role="Spectrum & LUFS Target",
                    plugin_ids=["voxengo-span", "youlean-loudness-meter"],
                    tip="Controlla bilanciamento tonale su SPAN e verifica -9 / -8 LUFS su Youlean.",
                ),
            ],
        ),
    ],
)
