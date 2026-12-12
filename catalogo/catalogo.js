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

// Armazenamento pode estar bloqueado (modo privado, iframe, cookies off): a página segue sem ele.
function lerTema() {
  try { return localStorage.getItem('ofs-libs-theme'); } catch { return null; }
}
function salvarTema(valor) {
  try { localStorage.setItem('ofs-libs-theme', valor); } catch { /* tema vale só nesta visita */ }
}

if (lerTema() === 'dark') document.documentElement.dataset.theme = 'dark';

document.addEventListener('DOMContentLoaded', () => {
  const nav = document.querySelector('header nav');
  if (!nav) return;
  const links = document.createElement('div');
  links.className = 'nav-links';
  while (nav.firstChild) links.append(nav.firstChild);
  nav.append(links);

  const button = document.createElement('button');
  button.className = 'theme-toggle';
  button.type = 'button';
  const update = () => {
    const dark = document.documentElement.dataset.theme === 'dark';
    button.textContent = dark ? 'Tema claro' : 'Tema escuro';
    button.setAttribute('aria-label', dark ? 'Ativar tema claro' : 'Ativar tema escuro');
    button.setAttribute('aria-pressed', String(dark));
  };
  button.addEventListener('click', () => {
    const dark = document.documentElement.dataset.theme !== 'dark';
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    salvarTema(dark ? 'dark' : 'light');
    update();
  });
  update();
  nav.append(button);
});
