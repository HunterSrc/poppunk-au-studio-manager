(() => {
  "use strict";

  const state = {
    status: null,
    plugins: [],
    discoveries: [],
    playbook: null,
    settings: null,
    filters: {
      category: "",
      tier: "",
      search: "",
    },
    liveProgress: {}, // plugin_id -> { progress, speed_mbps, downloaded_mb, total_mb, status, message }
    eventSource: null,
  };

  // ---------- DOM HELPERS ----------
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  function esc(str) {
    if (str === null || str === undefined) return "";
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function showToast(message, type = "info") {
    const container = $("#toast-container");
    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 4200);
  }

  function appendLog(message, timestamp) {
    const logEl = $("#activity-log");
    const first = logEl.firstElementChild;
    if (first && first.textContent.includes("In attesa di eventi")) {
      logEl.innerHTML = "";
    }
    const time = timestamp ? new Date(timestamp).toLocaleTimeString("it-IT") : new Date().toLocaleTimeString("it-IT");
    const entry = document.createElement("div");
    entry.className = "log-entry";
    entry.textContent = `[${time}] ${message}`;
    logEl.prepend(entry);
    while (logEl.children.length > 120) {
      logEl.lastElementChild.remove();
    }
  }

  async function apiFetch(url, options = {}) {
    const res = await fetch(url, {
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options,
    });
    if (!res.ok) {
      let detail = `Errore HTTP ${res.status}`;
      try {
        const data = await res.json();
        if (data.detail) detail = data.detail;
      } catch (_) {}
      throw new Error(detail);
    }
    return res.json();
  }

  // ---------- STATUS & KPI ----------
  async function loadStatus() {
    try {
      const data = await apiFetch("/api/status");
      state.status = data;
      renderStatus(data);
    } catch (err) {
      showToast(`Errore stato: ${err.message}`, "error");
    }
  }

  function renderStatus(s) {
    $("#os-mode-badge").textContent = s.os_mode || s.os_platform || "Studio Mode";
    const isMac = (s.os_platform || "").toLowerCase().includes("darwin") || (s.os_mode || "").toLowerCase().includes("mac");
    $("#btn-rescan-au").classList.toggle("hidden", !isMac);

    $("#kpi-total").textContent = s.total_plugins ?? 0;
    $("#kpi-tier-a").textContent = s.tier_a_count ?? 0;
    $("#kpi-downloaded").textContent = s.downloaded_count ?? 0;
    $("#kpi-installed").textContent = s.installed_count ?? 0;
    $("#kpi-discoveries").textContent = s.pending_discoveries ?? 0;
    $("#kpi-disk").textContent = `${Number(s.total_disk_mb || 0).toFixed(1)} MB`;

    const discBadge = $("#tab-disc-badge");
    if ((s.pending_discoveries || 0) > 0) {
      discBadge.textContent = s.pending_discoveries;
      discBadge.classList.remove("hidden");
    } else {
      discBadge.classList.add("hidden");
    }

    const qBadge = $("#tab-queue-badge");
    if ((s.active_downloads || 0) > 0) {
      qBadge.textContent = s.active_downloads;
      qBadge.classList.remove("hidden");
    } else {
      qBadge.classList.add("hidden");
    }
  }

  // ---------- PLUGINS ----------
  async function loadPlugins() {
    const params = new URLSearchParams();
    if (state.filters.category) params.set("category", state.filters.category);
    if (state.filters.tier) params.set("tier", state.filters.tier);
    if (state.filters.search) params.set("search", state.filters.search);

    try {
      const data = await apiFetch(`/api/plugins?${params.toString()}`);
      state.plugins = data.plugins || [];
      renderPlugins();
      renderQueue();
    } catch (err) {
      $("#plugins-grid").innerHTML = `<div class="empty-state">Errore caricamento plugin: ${esc(err.message)}</div>`;
    }
  }

  function renderPlugins() {
    const grid = $("#plugins-grid");
    if (!state.plugins.length) {
      grid.innerHTML = `<div class="empty-state">Nessun plugin trovato con i filtri attuali.</div>`;
      return;
    }

    grid.innerHTML = state.plugins
      .map((p) => {
        const live = state.liveProgress[p.id];
        const dlStatus = (live && live.status) || p.download_status || "not_downloaded";
        const progress = live && typeof live.progress === "number" ? live.progress : (p.download_progress || 0);
        const isTierA = p.tier === "direct";
        const isDownloaded = dlStatus === "downloaded" || dlStatus === "verified";
        const isDownloading = dlStatus === "downloading" || dlStatus === "verifying" || dlStatus === "queued";
        const isError = dlStatus === "failed";

        const secBadges = [];
        if (p.sha256) secBadges.push(`<span class="badge badge-sec" title="SHA-256 verificato">SHA-256</span>`);
        if (p.virustotal_status && p.virustotal_status !== "not_checked") {
          secBadges.push(`<span class="badge badge-sec">VT: ${esc(p.virustotal_status)}</span>`);
        }
        if (p.apple_signature_status && p.apple_signature_status !== "unknown") {
          secBadges.push(`<span class="badge badge-sec">Apple: ${esc(p.apple_signature_status)}</span>`);
        }

        let progressHtml = "";
        if (isDownloading || isError || isDownloaded) {
          const fillClass = isDownloaded ? "done" : isError ? "error" : "";
          const speedTxt = live && live.speed_mbps ? ` · ${live.speed_mbps.toFixed(1)} Mbps` : "";
          const labelTxt = isDownloaded
            ? "Scaricato & Verificato"
            : isError
            ? `Errore: ${esc(p.last_error || (live && live.message) || "fallito")}`
            : `${dlStatus} (${Math.round(progress)}%${speedTxt})`;
          progressHtml = `
            <div class="progress-wrap">
              <div class="progress-meta">
                <span>${labelTxt}</span>
                <span>${Math.round(progress)}%</span>
              </div>
              <div class="progress-bar-bg">
                <div class="progress-bar-fill ${fillClass}" style="width: ${Math.min(100, Math.max(0, progress))}%"></div>
              </div>
            </div>
          `;
        }

        const primaryBtn = isTierA
          ? `<button class="btn btn-primary btn-xs" data-action="download" data-id="${esc(p.id)}" ${isDownloading ? "disabled" : ""}>
              ${isDownloading ? "In corso..." : isDownloaded ? "Riscarica" : "Scarica"}
             </button>`
          : `<a class="btn btn-accent btn-xs" href="${esc(p.official_page_url)}" target="_blank" rel="noopener">Apri Sito Ufficiale</a>`;

        const openInstallerBtn = isDownloaded
          ? `<button class="btn btn-success btn-xs" data-action="open-installer" data-id="${esc(p.id)}">Apri Cartella / Installer</button>`
          : "";

        const docsBtn = p.docs_url
          ? `<a class="btn btn-ghost btn-xs" href="${esc(p.docs_url)}" target="_blank" rel="noopener">Manuale / Docs</a>`
          : "";

        return `
          <article class="plugin-card" data-plugin-id="${esc(p.id)}">
            <div class="card-header">
              <div>
                <div class="card-title">${esc(p.name)}</div>
                <div class="card-vendor">${esc(p.vendor)} · ${esc(p.category)}</div>
              </div>
              <label class="installed-toggle" title="Segna come installato su Mac">
                <input type="checkbox" data-action="toggle-installed" data-id="${esc(p.id)}" ${p.installed_on_mac ? "checked" : ""} />
                <span>Installato</span>
              </label>
            </div>

            <div class="badges-row">
              <span class="badge ${isTierA ? "badge-tier-a" : "badge-tier-b"}">
                ${isTierA ? "Tier A · Auto-Download" : "Tier B · Account/Manager"}
              </span>
              <span class="badge">${esc(p.format || "AU Apple Silicon")}</span>
              ${secBadges.join("")}
            </div>

            <p class="card-role">${esc(p.subcategory || "")}</p>
            ${progressHtml}

            <div class="card-actions">
              ${primaryBtn}
              ${openInstallerBtn}
              ${docsBtn}
              <button class="btn btn-secondary btn-xs" data-action="open-modal" data-id="${esc(p.id)}">
                Guida Pop Punk &amp; Installazione
              </button>
            </div>
          </article>
        `;
      })
      .join("");
  }

  // ---------- QUEUE TAB ----------
  function renderQueue() {
    const list = $("#queue-list");
    const activeOrDone = state.plugins.filter((p) => {
      const st = (state.liveProgress[p.id] && state.liveProgress[p.id].status) || p.download_status;
      return st && st !== "not_downloaded";
    });

    if (!activeOrDone.length) {
      list.innerHTML = `<div class="empty-state">Nessun download attivo o recente.</div>`;
      return;
    }

    list.innerHTML = activeOrDone
      .map((p) => {
        const live = state.liveProgress[p.id] || {};
        const st = live.status || p.download_status;
        const pct = typeof live.progress === "number" ? live.progress : (p.download_progress || 0);
        const speed = live.speed_mbps ? `${live.speed_mbps.toFixed(1)} Mbps` : "—";
        const sha = p.sha256 ? `<span class="badge badge-sec">SHA-256: ${esc(p.sha256.slice(0, 12))}…</span>` : "";

        return `
          <div class="queue-item">
            <div class="card-header">
              <div>
                <strong>${esc(p.name)}</strong>
                <span class="text-muted"> · ${esc(st)} · ${speed}</span>
              </div>
              ${sha}
            </div>
            <div class="progress-bar-bg">
              <div class="progress-bar-fill ${st === "downloaded" || st === "verified" ? "done" : st === "failed" ? "error" : ""}" style="width: ${Math.min(100, Math.max(0, pct))}%"></div>
            </div>
          </div>
        `;
      })
      .join("");
  }

  // ---------- DISCOVERIES ----------
  async function loadDiscoveries() {
    try {
      const data = await apiFetch("/api/discoveries?status=pending");
      state.discoveries = data.discoveries || data || [];
      renderDiscoveries();
    } catch (err) {
      $("#discoveries-list").innerHTML = `<div class="empty-state">Errore caricamento novità: ${esc(err.message)}</div>`;
    }
  }

  function renderDiscoveries() {
    const list = $("#discoveries-list");
    if (!state.discoveries.length) {
      list.innerHTML = `<div class="empty-state">Nessuna novità in attesa di approvazione.</div>`;
      return;
    }

    list.innerHTML = state.discoveries
      .map(
        (d) => `
        <div class="discovery-item">
          <div class="discovery-top">
            <div>
              <strong>${esc(d.title || d.name)}</strong>
              <div class="text-muted">${esc(d.source_feed || "RSS/GitHub")} · ${esc(d.vendor || "Vendor N/D")} · ${esc(d.category_guess || "")}</div>
              <p class="card-role">${esc(d.summary || "")}</p>
            </div>
            <div class="discovery-actions">
              ${d.url ? `<a class="btn btn-ghost btn-xs" href="${esc(d.url)}" target="_blank" rel="noopener">Apri Articolo</a>` : ""}
              <button class="btn btn-success btn-xs" data-action="approve-discovery" data-id="${esc(d.id)}">Approva</button>
              <button class="btn btn-danger btn-xs" data-action="dismiss-discovery" data-id="${esc(d.id)}">Scarta</button>
            </div>
          </div>
        </div>
      `
      )
      .join("");
  }

  // ---------- PLAYBOOK ----------
  async function loadPlaybook() {
    try {
      const data = await apiFetch("/api/playbook");
      state.playbook = data;
      renderPlaybook(data);
    } catch (err) {
      $("#playbook-sections").innerHTML = `<div class="empty-state">Errore caricamento playbook: ${esc(err.message)}</div>`;
    }
  }

  function renderPlaybook(pb) {
    $("#playbook-title").textContent = pb.title || "Playbook Pop Punk / Easycore";
    $("#playbook-refs").textContent = Array.isArray(pb.references) ? `Riferimenti: ${pb.references.join(" · ")}` : (pb.references || "");

    const container = $("#playbook-sections");
    const sections = pb.sections || [];
    if (!sections.length) {
      container.innerHTML = `<div class="empty-state">Nessuna sezione playbook disponibile.</div>`;
      return;
    }

    container.innerHTML = sections
      .map(
        (sec) => `
        <article class="playbook-card">
          <div>
            <h3>${esc(sec.icon || "🎛")} ${esc(sec.title)}</h3>
            <p class="text-muted">${esc(sec.summary || "")}</p>
          </div>
          ${(sec.signal_chain || [])
            .map(
              (step) => `
            <div class="chain-step">
              <div class="chain-step-title">${esc(step.step)}. ${esc(step.role)}</div>
              <p class="card-role">${esc(step.tip || "")}</p>
              <div class="chip-row">
                ${(step.plugin_ids || [])
                  .map((pid) => {
                    const found = state.plugins.find((p) => p.id === pid);
                    const label = found ? found.name : pid;
                    return `<button class="plugin-chip" data-action="open-modal" data-id="${esc(pid)}">${esc(label)}</button>`;
                  })
                  .join("")}
              </div>
            </div>
          `
            )
            .join("")}
        </article>
      `
      )
      .join("");
  }

  // ---------- SETTINGS ----------
  async function loadSettings() {
    try {
      const s = await apiFetch("/api/settings");
      state.settings = s;
      $("#set-download-dir").value = s.download_dir || "";
      $("#set-interval").value = s.check_interval_hours ?? 12;
      $("#set-concurrent").value = s.max_concurrent_downloads ?? 2;
      $("#set-auto-download").checked = Boolean(s.auto_download_verified);
      $("#set-vt-key").value = s.virustotal_api_key || "";
    } catch (err) {
      showToast(`Errore impostazioni: ${err.message}`, "error");
    }
  }

  // ---------- MODAL ----------
  function openPluginModal(pluginId) {
    const p = state.plugins.find((item) => item.id === pluginId);
    if (!p) {
      showToast("Plugin non trovato nella libreria corrente.", "error");
      return;
    }

    $("#modal-title").textContent = p.name;
    $("#modal-subtitle").textContent = `${p.vendor} · ${p.category} · ${p.subcategory || ""}`;

    const isTierA = p.tier === "direct";
    $("#modal-badges").innerHTML = `
      <span class="badge ${isTierA ? "badge-tier-a" : "badge-tier-b"}">${isTierA ? "Tier A · Auto-Download" : "Tier B · Account/Manager"}</span>
      <span class="badge">${esc(p.format || "AU Apple Silicon")}</span>
      ${p.version ? `<span class="badge">v${esc(p.version)}</span>` : ""}
    `;

    $("#modal-poppunk-guide").textContent = p.poppunk_usage_guide || "Nessuna guida Pop Punk specificata.";
    $("#modal-install-guide").textContent = p.install_guide_mac || "Segui l'installer ufficiale macOS AU.";
    $("#modal-au-names").textContent = Array.isArray(p.au_component_names)
      ? p.au_component_names.join(", ")
      : p.au_component_names || "N/D";
    $("#modal-sha256").textContent = p.sha256 || "Non ancora verificato";
    $("#modal-reviews").textContent = Array.isArray(p.review_sources)
      ? p.review_sources.join(" · ")
      : p.review_sources || "Fonti community Pop Punk / Logic Pro";

    const footer = $("#modal-footer-actions");
    const isDownloaded = p.download_status === "downloaded" || p.download_status === "verified";
    footer.innerHTML = `
      ${p.docs_url ? `<a class="btn btn-ghost" href="${esc(p.docs_url)}" target="_blank" rel="noopener">Manuale / Docs</a>` : ""}
      ${isTierA
        ? `<button class="btn btn-primary" data-action="download" data-id="${esc(p.id)}">Scarica Ora</button>`
        : `<a class="btn btn-accent" href="${esc(p.official_page_url)}" target="_blank" rel="noopener">Apri Sito Ufficiale</a>`}
      ${isDownloaded ? `<button class="btn btn-success" data-action="open-installer" data-id="${esc(p.id)}">Apri Cartella / Installer</button>` : ""}
    `;

    $("#plugin-modal").classList.remove("hidden");
  }

  function closeModal() {
    $("#plugin-modal").classList.add("hidden");
  }

  // ---------- SSE LIVE EVENTS ----------
  function connectSSE() {
    if (state.eventSource) {
      state.eventSource.close();
    }
    const pill = $("#sse-status");
    const text = pill.querySelector(".sse-text");
    pill.className = "sse-pill sse-connecting";
    text.textContent = "Connessione...";

    const es = new EventSource("/api/events");
    state.eventSource = es;

    es.onopen = () => {
      pill.className = "sse-pill sse-connected";
      text.textContent = "Live SSE";
    };

    es.onerror = () => {
      pill.className = "sse-pill sse-error";
      text.textContent = "Riconnessione...";
    };

    es.onmessage = (ev) => {
      try {
        const data = JSON.parse(ev.data);
        if (data.plugin_id) {
          state.liveProgress[data.plugin_id] = {
            status: data.status || data.type,
            progress: data.progress ?? 0,
            speed_mbps: data.speed_mbps,
            downloaded_mb: data.downloaded_mb,
            total_mb: data.total_mb,
            message: data.message,
          };
          renderPlugins();
          renderQueue();
        }
        if (data.message) {
          appendLog(data.message, data.timestamp);
        }
        if (
          data.type === "download_completed" ||
          data.type === "download_failed" ||
          data.type === "discovery_scan" ||
          data.type === "export_updated" ||
          data.type === "au_scan_complete"
        ) {
          loadStatus();
          loadPlugins();
          loadDiscoveries();
        }
      } catch (_) {}
    };
  }

  // ---------- EVENT LISTENERS ----------
  function bindEvents() {
    // Tabs
    $$(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        $$(".tab-btn").forEach((b) => {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        $$(".tab-panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");
        $(`#tab-${btn.dataset.tab}`).classList.add("active");
      });
    });

    // Category Pills
    $("#category-filters").addEventListener("click", (e) => {
      const pill = e.target.closest(".pill");
      if (!pill) return;
      $$("#category-filters .pill").forEach((p) => p.classList.remove("active"));
      pill.classList.add("active");
      state.filters.category = pill.dataset.category || "";
      loadPlugins();
    });

    $("#tier-filter").addEventListener("change", (e) => {
      state.filters.tier = e.target.value;
      loadPlugins();
    });

    let searchTimer = null;
    $("#search-input").addEventListener("input", (e) => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        state.filters.search = e.target.value.trim();
        loadPlugins();
      }, 220);
    });

    // Topbar actions
    $("#btn-download-all").addEventListener("click", async () => {
      try {
        await apiFetch("/api/downloads/start-all", { method: "POST" });
        showToast("Download di tutti i plugin Tier A avviato.", "success");
      } catch (err) {
        showToast(err.message, "error");
      }
    });

    const triggerScan = async () => {
      try {
        await apiFetch("/api/discoveries/scan-now", { method: "POST" });
        showToast("Scansione novità avviata.", "success");
        setTimeout(() => {
          loadDiscoveries();
          loadStatus();
        }, 1200);
      } catch (err) {
        showToast(err.message, "error");
      }
    };
    $("#btn-scan-discoveries").addEventListener("click", triggerScan);
    $("#btn-scan-discoveries-tab").addEventListener("click", triggerScan);

    $("#btn-rescan-au").addEventListener("click", async () => {
      try {
        await apiFetch("/api/macos/rescan-au", { method: "POST" });
        showToast("Scansione componenti AU Logic Pro completata.", "success");
        loadStatus();
        loadPlugins();
      } catch (err) {
        showToast(err.message, "error");
      }
    });

    $("#btn-clear-log").addEventListener("click", () => {
      $("#activity-log").innerHTML = `<div class="log-entry text-muted">Log pulito.</div>`;
    });

    // Delegated actions for cards, discoveries, playbook, modal
    document.body.addEventListener("click", async (e) => {
      const target = e.target.closest("[data-action]");
      if (!target) return;
      const action = target.dataset.action;
      const id = target.dataset.id;

      if (action === "open-modal") {
        openPluginModal(id);
      } else if (action === "download") {
        try {
          await apiFetch(`/api/plugins/${encodeURIComponent(id)}/download`, { method: "POST" });
          showToast(`Download avviato per ${id}`, "success");
        } catch (err) {
          showToast(err.message, "error");
        }
      } else if (action === "open-installer") {
        try {
          await apiFetch(`/api/plugins/${encodeURIComponent(id)}/open-installer`, { method: "POST" });
          showToast("Cartella / Installer aperto.", "success");
        } catch (err) {
          showToast(err.message, "error");
        }
      } else if (action === "approve-discovery") {
        try {
          await apiFetch(`/api/discoveries/${encodeURIComponent(id)}/approve`, { method: "POST" });
          showToast("Novità approvata e aggiunta alla libreria.", "success");
          loadDiscoveries();
          loadPlugins();
          loadStatus();
        } catch (err) {
          showToast(err.message, "error");
        }
      } else if (action === "dismiss-discovery") {
        try {
          await apiFetch(`/api/discoveries/${encodeURIComponent(id)}/dismiss`, { method: "POST" });
          showToast("Novità scartata.", "info");
          loadDiscoveries();
          loadStatus();
        } catch (err) {
          showToast(err.message, "error");
        }
      }
    });

    document.body.addEventListener("change", async (e) => {
      const target = e.target.closest("[data-action='toggle-installed']");
      if (!target) return;
      const id = target.dataset.id;
      try {
        await apiFetch(`/api/plugins/${encodeURIComponent(id)}/toggle-installed`, { method: "POST" });
        loadStatus();
      } catch (err) {
        showToast(err.message, "error");
        target.checked = !target.checked;
      }
    });

    // Settings form
    $("#settings-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const payload = {
        download_dir: $("#set-download-dir").value.trim(),
        check_interval_hours: Number($("#set-interval").value),
        max_concurrent_downloads: Number($("#set-concurrent").value),
        auto_download_verified: $("#set-auto-download").checked,
        virustotal_api_key: $("#set-vt-key").value.trim(),
      };
      try {
        await apiFetch("/api/settings", {
          method: "PUT",
          body: JSON.stringify(payload),
        });
        $("#settings-save-msg").textContent = "Salvato!";
        showToast("Impostazioni salvate.", "success");
        setTimeout(() => ($("#settings-save-msg").textContent = ""), 2500);
      } catch (err) {
        showToast(err.message, "error");
      }
    });

    $("#btn-export-guide").addEventListener("click", async () => {
      try {
        const res = await apiFetch("/api/export/guide", { method: "POST" });
        $("#export-status").textContent = res.guide_path ? `Esportato in: ${res.guide_path}` : "Guida esportata!";
        showToast("Guida Offline Mac esportata con successo.", "success");
      } catch (err) {
        showToast(err.message, "error");
      }
    });

    // Modal close
    $("#modal-close").addEventListener("click", closeModal);
    $("#modal-backdrop").addEventListener("click", closeModal);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeModal();
    });
  }

  // ---------- INIT ----------
  async function init() {
    bindEvents();
    connectSSE();
    await Promise.all([loadStatus(), loadPlugins(), loadDiscoveries(), loadPlaybook(), loadSettings()]);
  }

  document.addEventListener("DOMContentLoaded", init);
})();
