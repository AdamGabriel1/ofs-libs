const proposalForm = document.getElementById('manifest-form');
if (proposalForm) {
  const packageNameInput = document.getElementById('nome-pacote');
  const mainInput = document.getElementById('main');
  const authorInput = document.getElementById('autor');
  const forkInput = document.getElementById('fork');
  const errorBox = document.getElementById('form-erro');
  const output = document.getElementById('saida');
  const claimPreview = document.getElementById('preview-claim');
  const commandList = document.getElementById('comandos');

  packageNameInput.addEventListener('input', () => {
    if (mainInput.dataset.edited !== 'true') mainInput.value = `lib/${packageNameInput.value || 'minha-lib'}.ofs`;
  });
  mainInput.addEventListener('input', () => { mainInput.dataset.edited = 'true'; });
  authorInput.addEventListener('input', () => {
    if (!forkInput.dataset.edited) forkInput.value = authorInput.value ? `${authorInput.value}/ofs-libs` : '';
  });
  forkInput.addEventListener('input', () => { forkInput.dataset.edited = 'true'; });

  function escapeShell(value) { return `'${value.replaceAll("'", "'\\''")}'`; }

  function makeCommand(label, value) {
    const row = el('div', undefined, 'command-row');
    const code = el('code', value);
    const button = el('button', 'Copiar');
    button.type = 'button';
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(value);
        button.textContent = 'Copiado';
        window.setTimeout(() => { button.textContent = 'Copiar'; }, 1600);
      } catch { button.textContent = 'Selecione o comando'; }
    });
    row.setAttribute('aria-label', label);
    row.append(code, button);
    return row;
  }

  function addHeading(text) {
    const heading = el('h3', text);
    commandList.append(heading);
  }

  proposalForm.addEventListener('submit', (event) => {
    event.preventDefault();
    errorBox.hidden = true;
    if (!proposalForm.reportValidity()) return;

    const form = new FormData(proposalForm);
    const name = String(form.get('name')).trim();
    const version = String(form.get('version')).trim();
    const description = String(form.get('description')).trim().replace(/[\r\n]+/g, ' ');
    const author = String(form.get('author')).trim();
    const license = String(form.get('license')).trim();
    const main = String(form.get('main')).trim();
    const fork = String(form.get('fork')).trim();
    const tags = String(form.get('tags')).split(',').map((tag) => tag.trim()).filter(Boolean);
    const rawDeps = String(form.get('deps')).split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
    const deps = [];
    const depNames = new Set();
    let message = '';

    if (/[\r\n=]/.test(description)) message = 'A descrição deve ser uma linha e não pode conter o caractere =.';
    else if (main.startsWith('/') || main.split('/').includes('..') || !/^[A-Za-z0-9_./-]+\.ofs$/.test(main)) message = 'O módulo principal deve ser um caminho .ofs relativo e sem ..';
    else if (tags.some((tag) => !/^[a-z0-9][a-z0-9-]*$/.test(tag))) message = 'Use tags em minúsculas com letras, números e hífens.';
    else if (new Set(tags).size !== tags.length) message = 'Remova tags repetidas.';
    else if (rawDeps.some((line) => !/^([a-z0-9][a-z0-9-]*)\s*=\s*(\^?\d+\.\d+\.\d+)$/.test(line))) message = 'Dependência inválida. Use uma linha por pacote, como semver = ^0.1.0.';
    else {
      for (const line of rawDeps) {
        const [, depName, range] = line.match(/^([a-z0-9][a-z0-9-]*)\s*=\s*(\^?\d+\.\d+\.\d+)$/);
        if (depName === name || depNames.has(depName)) { message = 'Dependências não podem repetir o pacote nem aparecer mais de uma vez.'; break; }
        depNames.add(depName);
        deps.push([depName, range]);
      }
    }
    if (message) {
      errorBox.textContent = message;
      errorBox.hidden = false;
      output.hidden = true;
      return;
    }

    const claim = [
      `name = ${name}`,
      `version = ${version}`,
      `description = ${description}`,
      `author = ${author}`,
      `license = ${license}`,
      `main = ${main}`,
      'channel = beta',
      `tags = ${tags.join(', ')}`,
      'include = lib, README.md, LICENSE',
    ];
    if (deps.length) claim.push('', '[deps]', ...deps.map(([depName, range]) => `${depName} = ${range}`));
    claimPreview.textContent = `${claim.join('\n')}\n`;

    const [owner, repo] = fork.split('/');
    const branch = `proposta/${name}`;
    commandList.replaceChildren();
    addHeading('Crie a branch e prepare os arquivos');
    commandList.append(makeCommand('Clonar o fork', `git clone https://github.com/${owner}/${repo}.git`));
    commandList.append(makeCommand('Entrar na pasta', `cd ${escapeShell(repo)}`));
    commandList.append(makeCommand('Adicionar o repositório original', 'git remote add upstream https://github.com/AdamGabriel1/ofs-libs.git'));
    commandList.append(makeCommand('Atualizar a branch principal', 'git fetch upstream'));
    commandList.append(makeCommand('Criar branch a partir do projeto original', `git switch -c ${escapeShell(branch)} upstream/main`));
    commandList.append(makeCommand('Criar pastas do pacote', `mkdir -p ${escapeShell(`pacotes/${name}/lib`)} ${escapeShell(`pacotes/${name}/tests`)}`));
    const bytes = new TextEncoder().encode(claimPreview.textContent);
    const binary = Array.from(bytes, (byte) => String.fromCharCode(byte)).join('');
    commandList.append(makeCommand('Gravar o manifesto gerado', `printf '%s' '${btoa(binary)}' | base64 -d > ${escapeShell(`pacotes/${name}/ofs.claim`)}`));
    const addPending = `python3 - <<'PY'\nimport json\nfrom pathlib import Path\nname = ${JSON.stringify(name)}\npath = Path('catalogo/nao-registrados.json')\nitems = json.loads(path.read_text(encoding='utf-8'))\nif not any(item.get('name') == name for item in items):\n    items.append({'name': name, 'motivo': 'Nova proposta em revisão; aguarda validação e publicação.'})\npath.write_text(json.dumps(items, ensure_ascii=False, indent=2) + '\\n', encoding='utf-8')\nPY`;
    commandList.append(makeCommand('Registrar como proposta em revisão', addPending));
    commandList.append(makeCommand('Rodar os testes do pacote', `bash pacotes/${name}/tests/run.sh`));
    commandList.append(makeCommand('Atualizar e validar o status', 'python3 tools/gera_status.py && python3 tools/valida_registro.py'));
    commandList.append(makeCommand('Salvar e enviar a proposta', `git add pacotes/${name} catalogo/nao-registrados.json catalogo/status.json && git commit -m ${escapeShell(`feat(libs): propose ${name}`)} && git push -u origin ${escapeShell(branch)}`));
    addHeading('Abra o pull request');
    commandList.append(makeCommand('Criar o PR com GitHub CLI', `gh pr create --repo AdamGabriel1/ofs-libs --base main --head ${owner}:${branch} --title ${escapeShell(`feat(libs): add ${name}`)}`));
    const compareUrl = `https://github.com/AdamGabriel1/ofs-libs/compare/main...${encodeURIComponent(owner)}:${encodeURIComponent(branch)}?expand=1`;
    const prLink = externalLink('Ou abrir o comparador do GitHub ↗', compareUrl);
    prLink.className = 'text-link';
    commandList.append(prLink);
    output.hidden = false;
    output.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  document.getElementById('copiar-claim').addEventListener('click', async (event) => {
    const button = event.currentTarget;
    try {
      await navigator.clipboard.writeText(claimPreview.textContent);
      button.textContent = 'ofs.claim copiado';
      window.setTimeout(() => { button.textContent = 'Copiar ofs.claim'; }, 1600);
    } catch { button.textContent = 'Selecione o manifesto acima'; }
  });

  document.getElementById('baixar-claim').addEventListener('click', () => {
    const name = packageNameInput.value.trim();
    if (!/^[a-z0-9][a-z0-9-]{1,38}$/.test(name)) return;
    const blob = new Blob([claimPreview.textContent], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'ofs.claim';
    link.click();
    URL.revokeObjectURL(url);
  });
}
