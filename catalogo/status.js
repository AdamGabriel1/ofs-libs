const statusBody = document.getElementById('corpo');
if (statusBody) {
  const searchStatus = document.getElementById('busca-status');
  const statusFilter = document.getElementById('situacao');
  const statusResult = document.getElementById('resultado-status');
  const statusError = document.getElementById('erro-status');
  let entries = [];

  function drawStatus() {
    const query = searchStatus.value.trim().toLocaleLowerCase(siteLanguage);
    const state = statusFilter.value;
    const filtered = entries.filter((item) => {
      const text = [item.name, item.situacao, item.versao_claim, item.licenca, item.motivo].join(' ').toLocaleLowerCase(siteLanguage);
      return (!query || text.includes(query)) && (!state || item.situacao === state);
    });
    statusBody.replaceChildren();
    for (const item of filtered) {
      const row = el('tr');
      row.append(el('td', item.name));
      const state = el('td');
      state.append(el('span', item.situacao === 'publicado' ? t('publishedChip') : t('pending'), item.situacao === 'publicado' ? 'status-chip' : 'tag'));
      row.append(state, el('td', item.versao_claim), el('td', item.canal_latest || '—'), el('td', item.licenca), el('td', item.motivo || '—'));
      statusBody.append(row);
    }
    statusResult.textContent = t(filtered.length === 1 ? 'oneLibrary' : 'manyLibraries', { count: filtered.length });
  }

  fetch('status.json')
    .then((response) => { if (!response.ok) throw new Error(response.status); return response.json(); })
    .then((data) => { entries = Array.isArray(data) ? data : []; drawStatus(); })
    .catch(() => { statusError.hidden = false; });
  searchStatus.addEventListener('input', drawStatus);
  statusFilter.addEventListener('change', drawStatus);
}
