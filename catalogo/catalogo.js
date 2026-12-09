// Funções comuns do catálogo. Sem build e sem dependências.
// Tudo que vem do registro entra com textContent: descrições vêm de PRs externos e não podem virar HTML.
function el(tag, texto, classe) {
  const e = document.createElement(tag);
  if (texto !== undefined) e.textContent = texto;
  if (classe) e.className = classe;
  return e;
}

function tags(lista) {
  const p = el('p');
  for (const t of lista || []) p.append(el('span', t, 'tag'));
  return p;
}
