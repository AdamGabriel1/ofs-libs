// Detalhes da biblioteca selecionada em ?nome=.
const packageName = new URLSearchParams(location.search).get('nome') || '';
const repository = 'https://github.com/AdamGabriel1/ofs-libs';

function safeExternalLink(text, value) {
  let url;
  try { url = new URL(value); } catch { return null; }
  if (url.protocol !== 'https:') return null;
  return externalLink(text, url.href);
}

function packageLinks(target, items, emptyKey) {
  if (!items.length) {
    target.append(el('p', t(emptyKey), 'muted'));
    return;
  }
  const line = el('p');
  items.forEach(([name, range], index) => {
    const link = el('a', name, 'text-link');
    link.href = `pacote.html?nome=${encodeURIComponent(name)}`;
    line.append(index ? ' · ' : '', link, range ? ` ${range}` : '');
  });
  target.append(line);
}

function setupPackageTabs() {
  const tabs = [...document.querySelectorAll('.package-tabs a')];
  function showSection() {
    const selected = tabs.find((tab) => tab.hash === location.hash) || tabs[0];
    for (const tab of tabs) {
      document.getElementById(tab.hash.slice(1)).hidden = tab !== selected;
      if (tab === selected) tab.setAttribute('aria-current', 'page');
      else tab.removeAttribute('aria-current');
    }
  }
  window.addEventListener('hashchange', showSection);
  showSection();
}

async function loadPackageDocs(pkg, sourceUrl) {
  const status = document.getElementById('doc-status');
  try {
    const response = await fetch('documentacao.json');
    if (!response.ok) throw new Error(response.status);
    const docs = (await response.json())[pkg.name];
    if (docs?.intro) document.getElementById('sobre-resumo').textContent = docs.intro;
    if (docs?.example) {
      document.getElementById('exemplo-codigo').textContent = docs.example;
      document.getElementById('exemplo').hidden = false;
    }
    const modules = Object.entries(docs?.modules || {});
    if (!modules.length) {
      status.textContent = t('docsMissing');
      return;
    }
    status.textContent = t('docsInfo');
    const target = document.getElementById('doc-modulos');
    for (const [path, entries] of modules) {
      const section = el('section');
      section.append(el('h3', path));
      for (const [name, signature, summary, line] of entries) {
        const item = el('details', undefined, 'doc-item');
        const heading = el('summary');
        heading.append(el('code', name));
        const declaration = el('p');
        declaration.append(el('code', signature));
        item.append(heading, declaration);
        if (summary) item.append(el('p', summary));
        const file = path.split('/').map(encodeURIComponent).join('/');
        item.append(externalLink(t('viewCode'), `${sourceUrl}/${file}#L${line}`));
        section.append(item);
      }
      target.append(section);
    }
  } catch {
    status.textContent = t('docsError');
  }
}

fetch('../registry.json')
  .then((response) => { if (!response.ok) throw new Error(response.status); return response.json(); })
  .then((registry) => {
    const pkg = (registry.packages || []).find((item) => item.name === packageName);
    if (!pkg) {
      document.getElementById('nome').textContent = packageName || t('notFound');
      document.getElementById('erro').hidden = false;
      return;
    }
    const latest = pkg.channels && pkg.channels.latest;
    const current = (pkg.versions || {})[latest] || {};
    document.title = `${pkg.name} · OFS Libs`;
    document.getElementById('nome').textContent = pkg.name;
    document.getElementById('descricao').textContent = pkg.description || '';
    document.getElementById('sobre-resumo').textContent = pkg.description || t('noDescription');
    const facts = document.getElementById('sobre-metadados');
    for (const [label, value] of [[t('author'), pkg.author], [t('license'), pkg.license], [t('currentVersion'), latest]]) {
      if (!value) continue;
      const fact = el('div');
      fact.append(el('dt', label), el('dd', value));
      facts.append(fact);
    }

    const command = `ofs quarry add ${pkg.name}`;
    document.getElementById('comando').textContent = command;
    document.getElementById('copiar').addEventListener('click', async (event) => {
      const button = event.currentTarget;
      try {
        await navigator.clipboard.writeText(command);
        button.textContent = t('copied');
        window.setTimeout(() => { button.textContent = t('copy'); }, 1600);
      } catch { button.textContent = t('copyAbove'); }
    });

    packageLinks(document.getElementById('deps'), Object.entries(current.deps || {}), 'noDependencies');
    const dependents = registry.packages
      .filter((item) => pkg.name in (item.versions?.[item.channels?.latest]?.deps || {}))
      .map((item) => [item.name]);
    packageLinks(document.getElementById('usado-por'), dependents, 'noDependents');

    const versions = Object.entries(pkg.versions || {}).sort((a, b) =>
      String(b[1].date || '').localeCompare(String(a[1].date || '')) || b[0].localeCompare(a[0], undefined, { numeric: true }));
    const tableBody = document.getElementById('versoes');
    for (const [version, info] of versions) {
      const row = el('tr');
      for (const value of [version, info.channel, info.date, info.size != null ? `${info.size} bytes` : '', info.file]) row.append(el('td', value || ''));
      tableBody.append(row);
    }

    const links = document.getElementById('links');
    const path = `pacotes/${encodeURIComponent(pkg.name)}`;
    links.append(externalLink(t('readme'), `${repository}/blob/main/${path}/README.md`));
    if (current.url) {
      const download = safeExternalLink(t('versionDownload'), current.url);
      if (download) links.append(' · ', download);
    }
    links.append(' · ', externalLink(t('releases'), `${repository}/releases`));
    document.getElementById('detalhe').hidden = false;
    setupPackageTabs();
    loadPackageDocs(pkg, `${repository}/blob/main/${path}`);
  })
  .catch(() => { document.getElementById('erro').hidden = false; });
