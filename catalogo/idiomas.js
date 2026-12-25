// Ordem das traduções: português, inglês e espanhol.
const translations = {
  languageLabel: ["Idioma", "Language", "Idioma"],
  nav: ["Navegação principal", "Main navigation", "Navegación principal"],
  home: ["OFS Libs início", "OFS Libs home", "Inicio de OFS Libs"],
  catalog: ["Catálogo", "Catalog", "Catálogo"],
  publish: ["Publicar", "Publish", "Publicar"],
  status: ["Status", "Status", "Estado"],
  playground: ["Playground Ofsplay ↗", "Ofsplay playground ↗", "Playground Ofsplay ↗"],
  light: ["Tema claro", "Light theme", "Tema claro"],
  dark: ["Tema escuro", "Dark theme", "Tema oscuro"],
  enableLight: ["Ativar tema claro", "Switch to light theme", "Activar tema claro"],
  enableDark: ["Ativar tema escuro", "Switch to dark theme", "Activar tema oscuro"],
  mainTitle: ["OFS Libs · Bibliotecas abertas", "OFS Libs · Open libraries", "OFS Libs · Bibliotecas abiertas"],
  mainMeta: ["Bibliotecas abertas para a linguagem OFS. Pesquise, instale com Quarry e contribua pelo GitHub.", "Open libraries for OFS. Search, install with Quarry, and contribute on GitHub.", "Bibliotecas abiertas para OFS. Busca, instala con Quarry y contribuye en GitHub."],
  openEcosystem: ["ECOSSISTEMA ABERTO · OFS + QUARRY", "OPEN ECOSYSTEM · OFS + QUARRY", "ECOSISTEMA ABIERTO · OFS + QUARRY"],
  ideas: ["Boas ideias", "Good ideas", "Las buenas ideas"],
  become: ["viram bibliotecas.", "become libraries.", "se convierten en bibliotecas."],
  intro: ["Ferramentas feitas pela comunidade para criar com OFS. Encontre o pacote certo, instale em segundos ou traga sua própria biblioteca.", "Tools built by the community for OFS. Find the right package, install it in seconds, or share your own library.", "Herramientas creadas por la comunidad para OFS. Encuentra el paquete adecuado, instálalo en segundos o comparte tu biblioteca."],
  explore: ["Explorar bibliotecas", "Explore libraries", "Explorar bibliotecas"],
  contribute: ["Quero contribuir", "Contribute", "Quiero contribuir"],
  overview: ["Resumo do catálogo", "Catalog overview", "Resumen del catálogo"],
  publishedCount: ["bibliotecas publicadas", "published libraries", "bibliotecas publicadas"],
  tagCount: ["áreas de uso", "areas of use", "áreas de uso"],
  updated: ["registro atualizado", "registry updated", "registro actualizado"],
  catalogSection: ["01 / CATÁLOGO", "01 / CATALOG", "01 / CATÁLOGO"],
  findLibrary: ["Encontre sua próxima peça.", "Find your next library.", "Encuentra tu próxima biblioteca."],
  catalogNote: ["Pacotes verificados, versões assinadas e instalação pelo Quarry.", "Verified packages, signed versions, and installation through Quarry.", "Paquetes verificados, versiones firmadas e instalación con Quarry."],
  how: ["Como funciona ↗", "How it works ↗", "Cómo funciona ↗"],
  search: ["Buscar por nome, uso ou função", "Search by name, use, or function", "Busca por nombre, uso o función"],
  area: ["ÁREA", "AREA", "ÁREA"],
  allTags: ["Todas as áreas", "All areas", "Todas las áreas"],
  sort: ["ORDENAR", "SORT", "ORDENAR"],
  recent: ["Mais recentes", "Newest first", "Más recientes"],
  byName: ["Nome A–Z", "Name A–Z", "Nombre A–Z"],
  noResults: ["Nenhuma biblioteca por aqui.", "No libraries found.", "No se encontraron bibliotecas."],
  tryFilters: ["Tente outra busca ou remova o filtro selecionado.", "Try a different search or remove the selected filter.", "Prueba otra búsqueda o quita el filtro seleccionado."],
  reset: ["Limpar filtros", "Clear filters", "Borrar filtros"],
  registryError: ["Não foi possível carregar o registro agora. Tente novamente em instantes.", "Could not load the registry. Try again in a moment.", "No se pudo cargar el registro. Inténtalo de nuevo en unos momentos."],
  contributeSection: ["02 / CONTRIBUA", "02 / CONTRIBUTE", "02 / CONTRIBUYE"],
  yourLibrary: ["Uma biblioteca sua cabe aqui.", "Your library belongs here.", "Tu biblioteca tiene un lugar aquí."],
  prSteps: ["Prepare o pacote, abra um PR no GitHub e acompanhe as validações da CI.", "Prepare the package, open a PR on GitHub, and follow the CI checks.", "Prepara el paquete, abre un PR en GitHub y sigue las comprobaciones de CI."],
  proposal: ["Preparar uma proposta", "Prepare a proposal", "Preparar una propuesta"],
  pendingSection: ["03 / EM PREPARAÇÃO", "03 / IN PREPARATION", "03 / EN PREPARACIÓN"],
  upcoming: ["Novas peças no horizonte.", "More libraries on the way.", "Más bibliotecas en camino."],
  allStatus: ["Ver status completo ↗", "View full status ↗", "Ver estado completo ↗"],
  footer: ["Feito em comunidade. Distribuído pelo Quarry.", "Built by the community. Distributed through Quarry.", "Creado por la comunidad. Distribuido con Quarry."],
  apache: ["Licença Apache 2.0", "Apache 2.0 license", "Licencia Apache 2.0"],
  packageMeta: ["Detalhes, versões e instalação de uma biblioteca OFS.", "Details, versions, and installation for an OFS library.", "Detalles, versiones e instalación de una biblioteca OFS."],
  packageTitle: ["Biblioteca · OFS Libs", "Library · OFS Libs", "Biblioteca · OFS Libs"],
  packageSection: ["CATÁLOGO / BIBLIOTECA", "CATALOG / LIBRARY", "CATÁLOGO / BIBLIOTECA"],
  loading: ["Carregando…", "Loading…", "Cargando…"],
  packageError: ["Essa biblioteca não está no registro ou não pôde ser carregada.", "This library could not be loaded or is missing from the registry.", "No se pudo cargar esta biblioteca o no está en el registro."],
  packageTabs: ["Seções da biblioteca", "Library sections", "Secciones de la biblioteca"],
  about: ["Sobre", "About", "Acerca de"],
  docs: ["Documentação", "Documentation", "Documentación"],
  versions: ["Versões", "Versions", "Versiones"],
  purpose: ["O que ela faz", "What it does", "Qué hace"],
  install: ["INSTALAÇÃO", "INSTALLATION", "INSTALACIÓN"],
  addProject: ["Adicione ao seu projeto", "Add to your project", "Añade a tu proyecto"],
  copy: ["Copiar", "Copy", "Copiar"],
  runProject: ["Execute na pasta do projeto. O Quarry usa o catálogo OFS Libs por padrão.", "Run in your project folder. Quarry uses the OFS Libs catalog by default.", "Ejecuta el comando en la carpeta del proyecto. Quarry usa el catálogo OFS Libs por defecto."],
  dependencies: ["DEPENDÊNCIAS", "DEPENDENCIES", "DEPENDENCIAS"],
  uses: ["O que ela usa", "What it uses", "Qué usa"],
  reference: ["Referência da biblioteca", "Library reference", "Referencia de la biblioteca"],
  loadingDocs: ["Carregando referência…", "Loading reference…", "Cargando la referencia…"],
  history: ["HISTÓRICO", "HISTORY", "HISTORIAL"],
  publishedVersions: ["Versões publicadas", "Published versions", "Versiones publicadas"],
  versionHeader: ["VERSÃO", "VERSION", "VERSIÓN"],
  channel: ["CANAL", "CHANNEL", "CANAL"],
  date: ["DATA", "DATE", "FECHA"],
  size: ["TAMANHO", "SIZE", "TAMAÑO"],
  file: ["ARQUIVO", "FILE", "ARCHIVO"],
  contributeLink: ["Contribuir ↗", "Contribute ↗", "Contribuir ↗"],
  statusMeta: ["Status das bibliotecas OFS: publicadas ou em preparação.", "OFS library status: published or in preparation.", "Estado de las bibliotecas OFS: publicadas o en preparación."],
  statusTitle: ["Status das bibliotecas · OFS Libs", "Library status · OFS Libs", "Estado de las bibliotecas · OFS Libs"],
  statusSection: ["TRANSPARÊNCIA / REGISTRO", "TRANSPARENCY / REGISTRY", "TRANSPARENCIA / REGISTRO"],
  statusHeading: ["Status das bibliotecas.", "Library status.", "Estado de las bibliotecas."],
  statusIntro: ["O registro mostra as versões disponíveis no Quarry; esta página também acompanha as bibliotecas ainda em preparação.", "The registry lists versions available in Quarry. This page also tracks libraries in preparation.", "El registro muestra las versiones disponibles en Quarry. Esta página también sigue las bibliotecas en preparación."],
  statusSearch: ["Buscar biblioteca ou motivo", "Search by library or reason", "Buscar por biblioteca o motivo"],
  stateHeader: ["SITUAÇÃO", "STATUS", "ESTADO"],
  all: ["Todas", "All", "Todas"],
  published: ["Publicadas", "Published", "Publicadas"],
  pending: ["Em preparação", "In preparation", "En preparación"],
  libraryHeader: ["BIBLIOTECA", "LIBRARY", "BIBLIOTECA"],
  licenseHeader: ["LICENÇA", "LICENSE", "LICENCIA"],
  note: ["NOTA", "NOTE", "NOTA"],
  statusError: ["Não foi possível carregar status.json.", "Could not load status.json.", "No se pudo cargar status.json."],
  statusFooter: ["Dados atualizados pela CI do repositório.", "Data updated by the repository CI.", "Datos actualizados por la CI del repositorio."],
  proposeLink: ["Propor biblioteca ↗", "Propose a library ↗", "Proponer una biblioteca ↗"],
  publishMeta: ["Prepare uma biblioteca OFS e envie sua proposta pelo GitHub.", "Prepare an OFS library and submit your proposal on GitHub.", "Prepara una biblioteca OFS y envía tu propuesta en GitHub."],
  publishTitle: ["Publicar biblioteca · OFS Libs", "Publish a library · OFS Libs", "Publicar una biblioteca · OFS Libs"],
  publishSection: ["CONTRIBUIÇÃO / QUARRY", "CONTRIBUTION / QUARRY", "CONTRIBUCIÓN / QUARRY"],
  bringLibrary: ["Traga uma biblioteca.", "Share a library.", "Comparte una biblioteca."],
  publishIntro: ["Monte o manifesto, teste o pacote e envie um pull request. O GitHub cuida do login; a CI revisa o formato e executa os testes.", "Build the manifest, test the package, and submit a pull request. Sign in through GitHub. CI checks the format and runs the tests.", "Crea el manifiesto, prueba el paquete y envía un pull request. Inicia sesión en GitHub. La CI comprueba el formato y ejecuta las pruebas."],
  forkAction: ["Entrar e criar seu fork no GitHub ↗", "Sign in and fork on GitHub ↗", "Iniciar sesión y crear un fork en GitHub ↗"],
  proposalSteps: ["Etapas para propor uma biblioteca", "Steps to propose a library", "Pasos para proponer una biblioteca"],
  fork: ["Crie seu fork", "Create your fork", "Crea tu fork"],
  forkIntro: ["O botão abre o GitHub. Entre por lá e crie sua cópia do repositório para trabalhar com segurança.", "Open GitHub, sign in, and fork the repository to work on your copy.", "Abre GitHub, inicia sesión y crea un fork para trabajar en tu copia."],
  prepare: ["Prepare e teste", "Prepare and test", "Prepara y prueba"],
  prepareIntro: ["Use o manifesto abaixo, inclua licença e testes, e rode as verificações antes de enviar.", "Use the manifest below, add a license and tests, and run the checks before submitting.", "Usa el manifiesto de abajo, añade una licencia y pruebas, y ejecuta las comprobaciones antes de enviar."],
  openPr: ["Abra um PR", "Open a PR", "Abre un PR"],
  prIntroStart: ["Envie uma branch do seu fork para", "Submit a branch from your fork into", "Envía una rama de tu fork a"],
  prIntroEnd: [". A equipe revisa; só depois a release assinada entra no Quarry.", ". The team reviews the PR before publishing a signed release to Quarry.", ". El equipo revisa el PR antes de publicar una versión firmada en Quarry."],
  assistantSection: ["01 / ASSISTENTE", "01 / WIZARD", "01 / ASISTENTE"],
  generate: ["Gere o ofs.claim", "Generate the ofs.claim", "Genera el ofs.claim"],
  privacy: ["Esses dados são processados só nesta página. Nenhum token, senha ou conteúdo é enviado.", "Your data is processed on this page. No tokens, passwords, or form contents are sent.", "Los datos se procesan en esta página. No se envían tokens, contraseñas ni datos del formulario."],
  name: ["Nome do pacote", "Package name", "Nombre del paquete"],
  nameHint: ["Minúsculas, números e hífen; 2–39 caracteres.", "Use 2–39 lowercase letters, digits, or hyphens.", "Usa de 2 a 39 letras minúsculas, números o guiones."],
  initial: ["Versão inicial", "Initial version", "Versión inicial"],
  description: ["Descrição", "Description", "Descripción"],
  descHint: ["O que a biblioteca faz?", "What does the library do?", "¿Qué hace la biblioteca?"],
  githubUser: ["Usuário GitHub do autor", "Author's GitHub username", "Usuario de GitHub del autor"],
  license: ["Licença", "License", "Licencia"],
  mainModule: ["Módulo principal", "Main module", "Módulo principal"],
  moduleHint: ["Caminho relativo dentro de pacotes/<nome>.", "Relative path inside pacotes/<name>.", "Ruta relativa dentro de pacotes/<nombre>."],
  tagsHint: ["Separe as tags por vírgula.", "Separate tags with commas.", "Separa las etiquetas con comas."],
  tagsExample: ["texto, parser, rede", "text, parser, network", "texto, parser, red"],
  category: ["Categoria no catálogo", "Catalog category", "Categoría en el catálogo"],
  depsOptional: ["Dependências (opcional)", "Dependencies (optional)", "Dependencias (opcional)"],
  depsHint: ["Uma por linha, no formato nome = ^versão. As dependências precisam existir no registro.", "One per line, using name = ^version. Dependencies must exist in the registry.", "Una por línea, con el formato nombre = ^versión. Las dependencias deben existir en el registro."],
  yourFork: ["Seu fork no GitHub (owner/repositório)", "Your GitHub fork (owner/repository)", "Tu fork en GitHub (propietario/repositorio)"],
  generateSteps: ["Gerar manifesto e passos", "Generate manifest and steps", "Generar manifiesto y pasos"],
  manifest: ["Manifesto", "Manifest", "Manifiesto"],
  copyClaim: ["Copiar ofs.claim", "Copy ofs.claim", "Copiar ofs.claim"],
  downloadClaim: ["Baixar ofs.claim", "Download ofs.claim", "Descargar ofs.claim"],
  terminal: ["Próximos passos no terminal", "Next steps in the terminal", "Siguientes pasos en la terminal"],
  complete: ["Complete o pacote:", "Complete the package:", "Completa el paquete:"],
  completeStart: ["coloque o módulo principal,", "add the main module,", "añade el módulo principal,"],
  completeAnd: ["e", "and", "y"],
  completeEnd: ["dentro da pasta gerada.", "to the generated folder.", "a la carpeta generada."],
  reviewFlow: ["Fluxo de contribuição, sem publicação automática:", "Contribution workflow:", "Flujo de contribución:"],
  reviewDetail: ["seu PR passa pela CI e revisão; uma pessoa mantenedora cria a release e assina o pacote para o Quarry.", "CI checks and reviewers evaluate your PR. A maintainer creates the release and signs the Quarry package.", "Tu PR pasa por CI y revisión. La persona responsable crea la versión y firma el paquete para Quarry."],
  credentials: ["O login acontece no GitHub quando você cria seu fork, faz push ou abre o PR. O catálogo não recebe nem armazena sua credencial.", "You sign in through GitHub when you fork, push, or open a PR. The catalog never receives or stores your credentials.", "Inicias sesión en GitHub al crear el fork, hacer push o abrir el PR. El catálogo no recibe ni almacena tus credenciales."],
  reviewSection: ["02 / REVISÃO", "02 / REVIEW", "02 / REVISIÓN"],
  after: ["O que acontece depois?", "What happens next?", "¿Qué pasa después?"],
  ciReview: ["A CI verifica o manifesto, o registro, o status e as suítes de teste.", "CI checks the manifest, registry, and status, and runs the test suites.", "La CI comprueba el manifiesto, el registro y el estado, y ejecuta las pruebas."],
  humanReview: ["Uma pessoa revisa a API, a licença, a segurança e a documentação.", "A reviewer checks the API, license, security, and documentation.", "Una persona revisa la API, la licencia, la seguridad y la documentación."],
  releaseReview: ["Depois da aprovação, a mantenedora executa o processo de release e assinatura do Quarry.", "After approval, a maintainer releases and signs the package for Quarry.", "Tras la aprobación, la persona responsable publica y firma el paquete para Quarry."],
  readGuide: ["Ler o guia de contribuição ↗", "Read the contribution guide ↗", "Leer la guía de contribución ↗"],
  readRelease: ["Ler o processo completo de release ↗", "Read the full release process ↗", "Leer el proceso completo de publicación ↗"],
  reviewFooter: ["Propostas entram por pull request e passam por revisão.", "Proposals are submitted by pull request and reviewed.", "Las propuestas se envían mediante pull request y se revisan."],
  repository: ["Repositório ↗", "Repository ↗", "Repositorio ↗"],
  noDescription: ["Sem descrição disponível.", "No description available.", "No hay descripción disponible."],
  noLicense: ["licença não informada", "license not specified", "licencia sin indicar"],
  byAuthor: ["por {name}", "by {name}", "por {name}"],
  copyInstall: ["Copiar comando para instalar {name}", "Copy the command to install {name}", "Copiar el comando para instalar {name}"],
  copied: ["Copiado", "Copied", "Copiado"],
  selectCommand: ["Selecione o comando", "Select the command", "Selecciona el comando"],
  oneFound: ["{count} biblioteca encontrada", "{count} library found", "{count} biblioteca encontrada"],
  manyFound: ["{count} bibliotecas encontradas", "{count} libraries found", "{count} bibliotecas encontradas"],
  pendingChip: ["em preparação", "in preparation", "en preparación"],
  pendingReason: ["Pacote ainda não publicado no registro.", "Package not yet published in the registry.", "Paquete aún sin publicar en el registro."],
  publishedChip: ["Publicado", "Published", "Publicado"],
  oneLibrary: ["{count} biblioteca", "{count} library", "{count} biblioteca"],
  manyLibraries: ["{count} bibliotecas", "{count} libraries", "{count} bibliotecas"],
  docsMissing: ["Ainda não há uma referência gerada para esta biblioteca.", "A reference has not been generated for this library yet.", "Todavía no se ha generado una referencia para esta biblioteca."],
  docsInfo: ["Assinaturas e comentários extraídos do código no repositório.", "Signatures and comments extracted from the repository source.", "Firmas y comentarios extraídos del código del repositorio."],
  docsSourceNote: ["O README e os comentários aparecem no idioma em que foram escritos.", "The README and comments appear in their original language.", "El README y los comentarios aparecen en su idioma original."],
  viewCode: ["Ver no código", "View source", "Ver código fuente"],
  docsError: ["Não foi possível carregar a referência agora. O README está disponível na aba Sobre.", "Could not load the reference. The README is available in the About tab.", "No se pudo cargar la referencia. El README está disponible en la pestaña Acerca de."],
  notFound: ["Biblioteca não encontrada", "Library not found", "Biblioteca no encontrada"],
  author: ["Autor", "Author", "Autor"],
  currentVersion: ["Versão atual", "Current version", "Versión actual"],
  copyAbove: ["Copie o comando acima", "Copy the command above", "Copia el comando de arriba"],
  usedBy: ["Quem usa", "Used by", "Quién la usa"],
  noDependents: ["Nenhuma biblioteca do catálogo depende dela.", "No library in the catalog depends on it.", "Ninguna biblioteca del catálogo depende de ella."],
  exampleSection: ["EXEMPLO", "EXAMPLE", "EJEMPLO"],
  usage: ["Como usar", "How to use it", "Cómo usarla"],
  exampleNote: ["Em um projeto com o pacote instalado, troque a linha attach de caminho relativo pelo nome do pacote.", "In a project with the package installed, replace the relative attach path with the package name.", "En un proyecto con el paquete instalado, cambia la ruta relativa de attach por el nombre del paquete."],
  functionsFound: ["Funções: {names}", "Functions: {names}", "Funciones: {names}"],
  noDependencies: ["Nenhuma dependência declarada.", "No dependencies declared.", "No se declararon dependencias."],
  readme: ["README completo", "Full README", "README completo"],
  versionDownload: ["Download da versão", "Download this version", "Descargar esta versión"],
  releases: ["Histórico de releases", "Release history", "Historial de versiones"],
  descriptionError: ["A descrição deve ser uma linha e não pode conter o caractere =.", "Use one line for the description and omit the = character.", "Usa una línea para la descripción y evita el carácter =."],
  moduleError: ["O módulo principal deve ser um caminho .ofs relativo e sem ..", "Use a relative .ofs path for the main module without parent-directory segments.", "Usa una ruta relativa .ofs para el módulo principal, sin subir a la carpeta superior."],
  tagError: ["Use tags em minúsculas com letras, números e hífens.", "Use lowercase letters, digits, and hyphens in tags.", "Usa letras minúsculas, dígitos y guiones en las etiquetas."],
  duplicateTags: ["Remova tags repetidas.", "Remove duplicate tags.", "Quita las etiquetas repetidas."],
  dependencyError: ["Dependência inválida. Use uma linha por pacote, como semver = ^0.1.0.", "Invalid dependency. Use one line per package, such as semver = ^0.1.0.", "Dependencia inválida. Usa una línea por paquete, como semver = ^0.1.0."],
  duplicateDeps: ["Dependências não podem repetir o pacote nem aparecer mais de uma vez.", "Each dependency must be unique and different from the current package.", "Cada dependencia debe ser única y distinta del paquete actual."],
  createBranch: ["Crie a branch e prepare os arquivos", "Create the branch and prepare the files", "Crea la rama y prepara los archivos"],
  cloneFork: ["Clonar o fork", "Clone the fork", "Clonar el fork"],
  enterRepo: ["Entrar na pasta", "Enter the folder", "Entrar en la carpeta"],
  addUpstream: ["Adicionar o repositório original", "Add the upstream repository", "Añadir el repositorio original"],
  fetchUpstream: ["Atualizar a branch principal", "Fetch the main branch", "Actualizar la rama principal"],
  branchFromUpstream: ["Criar branch a partir do projeto original", "Create a branch from upstream", "Crear una rama desde el repositorio original"],
  createFolders: ["Criar pastas do pacote", "Create package folders", "Crear las carpetas del paquete"],
  writeManifest: ["Gravar o manifesto gerado", "Write the generated manifest", "Guardar el manifiesto generado"],
  registerProposal: ["Registrar como proposta em revisão", "Register as a proposal under review", "Registrar como propuesta en revisión"],
  runTests: ["Rodar os testes do pacote", "Run the package tests", "Ejecutar las pruebas del paquete"],
  validateStatus: ["Atualizar e validar o status", "Refresh and validate package status", "Actualizar y validar el estado"],
  pushProposal: ["Salvar e enviar a proposta", "Commit and push the proposal", "Guardar y enviar la propuesta"],
  openPullRequest: ["Abra o pull request", "Open the pull request", "Abre el pull request"],
  ghPr: ["Criar o PR com GitHub CLI", "Open the PR with GitHub CLI", "Abrir el PR con GitHub CLI"],
  compare: ["Ou abrir o comparador do GitHub ↗", "Or open GitHub Compare ↗", "O abre la comparación en GitHub ↗"],
  claimCopied: ["ofs.claim copiado", "ofs.claim copied", "ofs.claim copiado"],
  selectManifest: ["Selecione o manifesto acima", "Select the manifest above", "Selecciona el manifiesto de arriba"],
};

const languageOrder = ['pt-BR', 'en', 'es'];
const requestedLanguage = new URLSearchParams(location.search).get('lang');
let savedLanguage;
try {
  savedLanguage = localStorage.getItem('ofs-libs-language');
} catch {
  // O parâmetro lang também funciona em uma sessão sem armazenamento.
}
const siteLanguage = [requestedLanguage, savedLanguage].find(
  (language) => languageOrder.includes(language)
) || 'pt-BR';

function t(key, values = {}) {
  const message = translations[key][languageOrder.indexOf(siteLanguage)];
  return message.replace(/\{(\w+)\}/g, (placeholder, name) => values[name] ?? placeholder);
}

document.documentElement.lang = siteLanguage;
for (const element of document.querySelectorAll('[data-i18n]')) {
  element.textContent = t(element.dataset.i18n);
}
for (const attribute of ['aria-label', 'placeholder', 'content']) {
  const marker = `data-i18n-${attribute}`;
  for (const element of document.querySelectorAll(`[${marker}]`)) {
    element.setAttribute(attribute, t(element.getAttribute(marker)));
  }
}

const languageSelect = document.querySelector('.language-select');
if (languageSelect) {
  languageSelect.value = siteLanguage;
  languageSelect.setAttribute('aria-label', t('languageLabel'));
  languageSelect.hidden = false;
  function saveLanguage(language) {
    try {
      localStorage.setItem('ofs-libs-language', language);
    } catch {
      // A URL ainda preserva a escolha nesta página.
    }
  }
  if (languageOrder.includes(requestedLanguage)) saveLanguage(siteLanguage);
  languageSelect.addEventListener('change', () => {
    const language = languageSelect.value;
    if (!languageOrder.includes(language)) return;
    saveLanguage(language);
    const url = new URL(location.href); // atual: a busca muda a URL depois do carregamento
    url.searchParams.set('lang', language);
    location.assign(url.href);
  });
}
