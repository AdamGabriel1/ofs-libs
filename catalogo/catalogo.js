// Catálogo do OFS Libs. Valores do registro entram sempre por textContent.
function el(tag, texto, classe) {
  const node = document.createElement(tag);
  if (texto !== undefined && texto !== null) node.textContent = String(texto);
  if (classe) node.className = classe;
  return node;
}

function tags(lista) {
  const group = el('div', undefined, 'tag-list');
  for (const tag of lista || []) group.append(el('span', tag, 'tag'));
  return group;
}

function externalLink(texto, url) {
  const a = el('a', texto);
  a.href = url;
  a.target = '_blank';
  a.rel = 'noopener noreferrer';
  return a;
}

function setupTheme() {
  const root = document.documentElement;
  const button = document.querySelector('.theme-toggle');
  if (!button) return;
  // Sem armazenamento (navegador bloqueado), o tema volta ao padrao e o botao segue funcionando.
  let theme = null;
  try { theme = localStorage.getItem('ofs-libs-theme'); } catch (_) {}
  root.dataset.theme = theme === 'dark' ? 'dark' : 'light';
  const update = () => {
    const dark = root.dataset.theme === 'dark';
    button.textContent = dark ? t('light') : t('dark');
    button.setAttribute('aria-label', dark ? t('enableLight') : t('enableDark'));
    button.setAttribute('aria-pressed', String(dark));
  };
  update();
  button.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('ofs-libs-theme', next); } catch (_) {}
    update();
  });
}

function setupCatalog() {
  const list = document.getElementById('lista');
  if (!list) return;
  const search = document.getElementById('busca');
  const tagFilter = document.getElementById('filtro-tag');
  const order = document.getElementById('ordem');
  const empty = document.getElementById('vazio');
  const error = document.getElementById('erro');
  const result = document.getElementById('resultado');
  const packagesStat = document.getElementById('stat-publicadas');
  const tagsStat = document.getElementById('stat-tags');
  const updatedStat = document.getElementById('stat-versao');
  const unlistedSection = document.getElementById('fora');
  const unlistedList = document.getElementById('lista-fora');
  let packages = [];
  let unlisted = [];

  const latestInfo = (pkg) => {
    const version = pkg.channels && pkg.channels.latest;
    return { version, info: (pkg.versions || {})[version] || {} };
  };

  function drawPackages() {
    const query = (search.value || '').trim().toLocaleLowerCase(siteLanguage);
    const tag = tagFilter.value;
    const filtered = packages.filter((pkg) => {
      const searchable = [pkg.name, pkg.description, pkg.author, ...(pkg.tags || [])]
        .join(' ').toLocaleLowerCase(siteLanguage);
      return (!query || searchable.includes(query)) && (!tag || (pkg.tags || []).includes(tag));
    });
    filtered.sort((a, b) => {
      if (order.value === 'nome') return a.name.localeCompare(b.name, siteLanguage);
      const aDate = latestInfo(a).info.date || '';
      const bDate = latestInfo(b).info.date || '';
      return bDate.localeCompare(aDate) || a.name.localeCompare(b.name, siteLanguage);
    });
    list.replaceChildren();
    for (const pkg of filtered) {
      const { version, info } = latestInfo(pkg);
      const card = el('article', undefined, 'package-card');
      const top = el('div', undefined, 'package-card-top');
      const heading = el('h3');
      const detail = el('a', pkg.name, 'package-name');
      detail.href = `pacote.html?nome=${encodeURIComponent(pkg.name)}`;
      heading.append(detail);
      top.append(heading, el('span', info.channel || 'latest', 'version-chip'));
      card.append(top, el('p', pkg.description || t('noDescription'), 'package-description'));
      card.append(tags(pkg.tags));

      const meta = el('div', undefined, 'package-meta');
      meta.append(el('span', `v${version || '?'}`), el('span', pkg.license || t('noLicense')));
      if (pkg.author) meta.append(el('span', t('byAuthor', { name: pkg.author })));
      card.append(meta);

      const footer = el('div', undefined, 'package-card-footer');
      const install = el('code', `ofs quarry add ${pkg.name}`);
      const copy = el('button', t('copy'), 'copy-button');
      copy.type = 'button';
      copy.setAttribute('aria-label', t('copyInstall', { name: pkg.name }));
      copy.addEventListener('click', async () => {
        try {
          await navigator.clipboard.writeText(`ofs quarry add ${pkg.name}`);
          copy.textContent = t('copied');
          window.setTimeout(() => { copy.textContent = t('copy'); }, 1600);
        } catch {
          copy.textContent = t('selectCommand');
          install.focus();
        }
      });
      footer.append(install, copy);
      card.append(footer);
      list.append(card);
    }
    const count = filtered.length;
    result.textContent = t(count === 1 ? 'oneFound' : 'manyFound', { count });
    empty.hidden = count > 0;
  }

  function drawUnlisted() {
    unlistedList.replaceChildren();
    for (const item of unlisted) {
      const card = el('article', undefined, 'unlisted-card');
      card.append(el('h3', item.name), el('span', t('pendingChip'), 'status-chip'));
      card.append(el('p', item.motivo || t('pendingReason'), 'muted'));
      unlistedList.append(card);
    }
    unlistedSection.hidden = unlisted.length === 0;
  }

  Promise.all([
    fetch('../registry.json').then((response) => { if (!response.ok) throw new Error(response.status); return response.json(); }),
    fetch('nao-registrados.json').then((response) => response.ok ? response.json() : []),
  ]).then(([registry, pending]) => {
    packages = Array.isArray(registry.packages) ? registry.packages : [];
    unlisted = Array.isArray(pending) ? pending : [];
    const allTags = [...new Set(packages.flatMap((pkg) => pkg.tags || []))]
      .sort((a, b) => a.localeCompare(b, siteLanguage));
    for (const tag of allTags) {
      const option = el('option', tag);
      option.value = tag;
      tagFilter.append(option);
    }
    packagesStat.textContent = String(packages.length).padStart(2, '0');
    tagsStat.textContent = String(allTags.length).padStart(2, '0');
    updatedStat.textContent = registry.updated || '—';
    if (registry.updated) updatedStat.dateTime = registry.updated;
    error.hidden = true;
    drawPackages();
    drawUnlisted();
  }).catch(() => {
    error.hidden = false;
    empty.hidden = true;
    result.textContent = '';
  });

  search.addEventListener('input', drawPackages);
  tagFilter.addEventListener('change', drawPackages);
  order.addEventListener('change', drawPackages);
  document.getElementById('limpar-filtros').addEventListener('click', () => {
    search.value = '';
    tagFilter.value = '';
    order.value = 'recentes';
    drawPackages();
  });
}

function setupOrbit() {
  const orbit = document.querySelector('.hero-orbit');
  if (!orbit) return;
  const track = orbit.querySelector('.orbit-track');
  const satellites = [...orbit.querySelectorAll('.orbit-satellite')];
  const length = track.getTotalLength();
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let frame;

  function place(progress) {
    satellites.forEach((satellite, index) => {
      const offset = (progress + index / satellites.length) % 1;
      const point = track.getPointAtLength(length * offset);
      satellite.setAttribute('transform', `translate(${point.x} ${point.y})`);
    });
  }

  function animate(now) {
    place((now % 24000) / 24000);
    frame = requestAnimationFrame(animate);
  }

  function updateMotion() {
    cancelAnimationFrame(frame);
    if (reduced.matches) place(0);
    else frame = requestAnimationFrame(animate);
  }

  reduced.addEventListener('change', updateMotion);
  updateMotion();
}

document.addEventListener('DOMContentLoaded', () => {
  setupTheme();
  setupCatalog();
  setupOrbit();
});
