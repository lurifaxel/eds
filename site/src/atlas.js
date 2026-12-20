(() => {
  const data = window.EDS_ATLAS;
  const nav = document.getElementById("navigation");
  const trackGrid = document.getElementById("track-grid");
  const filterButtons = [...document.querySelectorAll("[data-track-filter]")];
  const search = document.getElementById("site-search");
  const menu = document.getElementById("sidebar");
  const menuToggle = document.getElementById("menu-toggle");
  const sectionNames = [
    ["overview", "Overview"], ["tracks", "Research tracks"],
    ["status", "Current status"], ["roadmap", "Roadmap"],
    ["method", "Evidence and decisions"], ["source", "Source of truth"]
  ];
  document.getElementById("track-count").textContent = String(data.tracks.length).padStart(2, "0");
  document.getElementById("mission-copy").innerHTML = data.mission;
  document.getElementById("status-copy").innerHTML = data.status;
  document.getElementById("roadmap-copy").innerHTML = data.roadmap;
  document.getElementById("decisions-copy").innerHTML = data.decisions;

  const navTrackRows = data.tracks.map((track) => [track.id.toLowerCase(), `${track.id} · ${track.shortName}`]);
  for (const [id, title] of [...sectionNames.slice(0, 2), ...navTrackRows, ...sectionNames.slice(2)]) {
    const anchor = document.createElement("a");
    anchor.className = "nav-item";
    anchor.href = `#${id}`;
    anchor.innerHTML = `<span class="nav-index">${String(nav.children.length + 1).padStart(2, "0")}</span><span>${escapeHtml(title)}</span>`;
    nav.append(anchor);
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (char) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
  }
  function renderTracks(filter = "all", query = "") {
    const normalized = query.trim().toLowerCase();
    const matches = data.tracks.filter((track) => {
      const byStatus = filter === "all" || track.allocation.toLowerCase() === filter;
      const content = `${track.id} ${track.name} ${track.objective} ${track.detailText}`.toLowerCase();
      return byStatus && (!normalized || content.includes(normalized));
    });
    trackGrid.replaceChildren();
    if (!matches.length) {
      trackGrid.innerHTML = '<p class="no-results">No tracks match that search. Try another term.</p>';
      return;
    }
    for (const track of matches) {
      const card = document.createElement("article");
      card.className = `track-card ${track.id === "T03" ? "wide" : ""}`;
      card.id = track.id.toLowerCase();
      card.dataset.searchable = "true";
      card.innerHTML = `<div class="track-top"><div class="track-id"><span>${escapeHtml(track.id.slice(1))}</span>${escapeHtml(track.id)}</div><span class="track-status ${escapeHtml(track.allocation)}">${escapeHtml(track.allocation)}</span></div>
        <h3>${escapeHtml(track.name)}</h3><p>${escapeHtml(track.objective)}</p>
        <div class="track-footer"><span class="track-score">Provisional score <strong>${escapeHtml(track.total)}</strong> / 18 · ${escapeHtml(track.effort)}% effort</span><button class="track-open" type="button" aria-expanded="false">Track details</button></div>
        <div class="track-detail prose">${track.content}</div>`;
      card.querySelector(".track-open").addEventListener("click", (event) => {
        const expanded = card.classList.toggle("expanded");
        event.currentTarget.setAttribute("aria-expanded", String(expanded));
      });
      trackGrid.append(card);
    }
  }
  function searchPage(query) {
    const normalized = query.trim().toLowerCase();
    if (!normalized) {
      document.querySelectorAll(".page-section").forEach((section) => section.classList.remove("hidden-by-search", "search-match"));
      renderTracks(currentFilter);
      return;
    }
    const sectionIds = ["overview", "status", "roadmap", "method", "source"];
    for (const id of sectionIds) {
      const section = document.getElementById(id);
      const haystack = section.innerText.toLowerCase();
      const matches = haystack.includes(normalized);
      section.classList.toggle("hidden-by-search", !matches);
      section.classList.toggle("search-match", matches);
    }
    document.getElementById("tracks").classList.remove("hidden-by-search");
    renderTracks(currentFilter, normalized);
    document.getElementById("tracks").classList.toggle("hidden-by-search", !trackGrid.querySelector(".track-card"));
    document.getElementById("tracks").classList.toggle("search-match", Boolean(trackGrid.querySelector(".track-card")));
  }
  let currentFilter = "all";
  renderTracks();
  filterButtons.forEach((button) => button.addEventListener("click", () => {
    currentFilter = button.dataset.trackFilter;
    filterButtons.forEach((item) => {
      const active = item === button;
      item.classList.toggle("active", active);
      item.setAttribute("aria-pressed", String(active));
    });
    renderTracks(currentFilter, search.value);
  }));
  search.addEventListener("input", () => searchPage(search.value));
  document.addEventListener("keydown", (event) => {
    if (event.key === "/" && document.activeElement !== search && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
      event.preventDefault(); search.focus();
    }
    if (event.key === "Escape" && document.activeElement === search) { search.value = ""; searchPage(""); search.blur(); }
  });
  menuToggle.addEventListener("click", () => {
    const open = menu.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", String(open));
  });
  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) { menu.classList.remove("open"); menuToggle.setAttribute("aria-expanded", "false"); }
  });
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        nav.querySelectorAll("a").forEach((anchor) => anchor.classList.toggle("active", anchor.hash === `#${entry.target.id}`));
      }
    }
  }, {rootMargin:"-20% 0px -65% 0px"});
  document.querySelectorAll("main > section").forEach((section) => observer.observe(section));
})();
