// Página de detalhe: lê ?nome= do registro e monta a visão do pacote.
const nome = new URLSearchParams(location.search).get('nome') || '';
const repo = 'https://github.com/AdamGabriel1/ofs-libs';

// Só https: evita javascript:, data: e http: vindos do registro.
function ehHttps(url) {
  try { return new URL(url).protocol === 'https:'; } catch { return false; }
}

function link(texto, href) {
  const a = el('a', texto);
  a.href = href;
  a.rel = 'noopener noreferrer';
  return a;
}

fetch('../registry.json')
  .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
  .then(reg => {
    const p = (reg.packages || []).find(x => x.name === nome);
    if (!p) { document.getElementById('erro').hidden = false; document.getElementById('nome').textContent = nome; return; }
    const latest = p.channels && p.channels.latest;
    const v = (p.versions || {})[latest] || {};
    document.title = `${p.name} · Catálogo OFS`;
    document.getElementById('nome').textContent = p.name;
    document.getElementById('descricao').textContent = p.description || '';

    document.getElementById('comando').textContent =
      `ofs quarry add ${p.name}`;

    const deps = document.getElementById('deps');
    const d = Object.entries(v.deps || {});
    deps.append(d.length ? el('p', d.map(([k, f]) => `${k} ${f}`).join(', ')) : el('p', 'Nenhuma.', 'meta'));

    const corpo = document.getElementById('versoes');
    for (const [ver, info] of Object.entries(p.versions || {})) {
      const tr = el('tr');
      for (const c of [ver, info.channel, info.date, info.size != null ? `${info.size} bytes` : '', info.file]) {
        tr.append(el('td', c || ''));
      }
      corpo.append(tr);
    }

    const links = document.getElementById('links');
    links.append(link('Código e README', `${repo}/tree/main/pacotes/${p.name}`), ' · ');
    if (ehHttps(v.url)) links.append(link('Download da versão', v.url), ' · ');
    links.append(link('Histórico de releases', `${repo}/releases`));

    document.getElementById('detalhe').hidden = false;
  })
  .catch(() => { document.getElementById('erro').hidden = false; document.getElementById('nome').textContent = nome || 'Pacote'; });
