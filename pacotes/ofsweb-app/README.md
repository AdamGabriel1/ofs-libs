# ofsweb-app

Base para aplicações web de páginas sobre o `ofsweb`: moldura HTML comum, menu, avisos, formulários com token CSRF e validação, páginas privadas, login e páginas de erro.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ofsweb_app}`.

```ofs
attach {F:../lib/ofsweb_app.ofs}

core main() {
    // em producao, leia a chave do ambiente; nunca a deixe no codigo
    forge w: AppWeb = appweb_nova("Recados", "chave-de-exemplo-com-mais-de-32-bytes!");
    forge recados: Array<obsidian> = [];
    appweb_get(w, "/", geode (c: AppCtx) -> Response {
        forge v: Map<obsidian, obsidian> = map.new<obsidian, obsidian>();
        forge lista: obsidian = "";
        cycle (r in recados) { lista = lista + "<li>" + appweb_esc(r) + "</li>"; }
        return appweb_html(c, "Recados", "<ul>" + lista + "</ul>" + appweb_form(c, "/", [appweb_campo("texto", "Recado")], v, v));
    });
    appweb_post(w, "/", geode (c: AppCtx) -> Response {
        if (appweb_valida(c, [appweb_campo("texto", "Recado")]).len() > 0) { return appweb_vai(c, "/", "Escreva algo."); }
        ofs_array_push(recados, c.campos.get("texto", ""));
        return appweb_vai(c, "/", "Recado gravado.");
    });
    // para atender de verdade: appweb_serve(w, 8080);
    echo(ofsweb.dispatch(w.app, ofsweb.parse("GET / HTTP/1.1\r\n\r\n")).status);     // 200
}
```

## API

| Função | O que faz |
|---|---|
| `appweb_nova(nome: obsidian, chave: obsidian) -> AppWeb` | Aplicacao nova. `chave` assina os tokens de formulario: 32 bytes ou mais, secreta e fixa entre reinicios. Ja responde em /saude e poe as paginas de erro na moldura. |
| `appweb_moldura(w: AppWeb, html: obsidian) -> void` | Troca a moldura. Use {{titulo}}, {{nome}}, {{menu}}, {{aviso}} e {{conteudo}}. |
| `appweb_menu(w: AppWeb, titulo: obsidian, caminho: obsidian) -> void` | Acrescenta um item ao menu. |
| `appweb_get(w: AppWeb, caminho: obsidian, trata: vein(AppCtx) -> Response) -> void` | Trata GET num caminho (aceita :parametros, lidos com appweb_param). |
| `appweb_post(w: AppWeb, caminho: obsidian, trata: vein(AppCtx) -> Response) -> void` | Trata POST de formulario. Sem token CSRF valido responde 403, com formulario malformado 400, e o tratador nem roda. |
| `appweb_get_privado(w: AppWeb, caminho: obsidian, trata: vein(AppCtx) -> Response) -> void` | Como appweb_get, mas so para quem entrou: os outros vao para a pagina de login. |
| `appweb_post_privado(w: AppWeb, caminho: obsidian, trata: vein(AppCtx) -> Response) -> void` | Como appweb_post, mas so para quem entrou. |
| `appweb_login(w: AppWeb, caminho: obsidian) -> void` | Endereco da pagina de login, para onde vao as visitas a paginas privadas. |
| `appweb_param(c: AppCtx, nome: obsidian) -> obsidian` | Parametro do caminho, como :id. |
| `appweb_html(c: AppCtx, titulo: obsidian, conteudo: obsidian, status: stone = 200) -> Response` | Pagina na moldura, com o aviso pendente. `titulo` e escapado; `conteudo` ja e HTML: passe dados por appweb_esc. |
| `appweb_esc(s: obsidian) -> obsidian` | Escapa um texto para por no HTML. |
| `appweb_vai(c: AppCtx, caminho: obsidian, aviso: obsidian = "") -> Response` | Redireciona (303) para um caminho deste site, com um aviso para a proxima pagina. Caminho de outro site e erro (quake). |
| `appweb_entra(c: AppCtx, usuario: obsidian) -> void` | Registra o login. Troca o numero da sessao, para que um numero plantado antes nao sirva. Confira a senha antes, por exemplo com o pacote senha. |
| `appweb_usuario(c: AppCtx) -> obsidian` | Quem entrou, ou "". |
| `appweb_sai(c: AppCtx, caminho: obsidian) -> Response` | Encerra a sessao e redireciona. |
| `appweb_campo(nome: obsidian, rotulo: obsidian, tipo: obsidian = "texto", obrigatorio: bool = true, max: stone = 500) -> AppCampo` | Descreve um campo de formulario. `max` limita o tamanho em bytes. |
| `appweb_valida(c: AppCtx, campos: Array<AppCampo>) -> Map<obsidian, obsidian>` | Confere c.campos. Devolve as mensagens por nome de campo; mapa vazio = tudo certo. |
| `appweb_form(c: AppCtx, acao: obsidian, campos: Array<AppCampo>, valores: Map<obsidian, obsidian>, erros: Map<obsidian, obsidian>, botao: obsidian = "Enviar") -> obsidian` | Formulario POST pronto, com token CSRF, rotulos ligados aos campos e as mensagens de erro. `valores` preenche os campos (senha nunca volta para a pagina). |
| `appweb_serve(w: AppWeb, porta: stone) -> stone` | Atende em 127.0.0.1 na porta dada. So volta se nao conseguir abrir a porta. |

Tipos:

```ofs
monolith AppMenu { titulo: obsidian  caminho: obsidian }
monolith AppWeb { app: App  nome: obsidian  chave: obsidian  menu: Array<AppMenu>  st: Array<obsidian> }
monolith AppCtx { w: AppWeb  req: Request  sessao: SessionRef  campos: Map<obsidian, obsidian> }
monolith AppCampo { nome: obsidian  rotulo: obsidian  tipo: obsidian  obrigatorio: bool  max: stone }
```

## Notas

- O login troca o número da sessão, e os redirecionamentos só aceitam caminhos do próprio site. A senha é conferida por você, por exemplo com o pacote `senha`.

## Limites

- Os limites do `ofsweb` valem aqui: sem TLS (use um proxy na frente) e sessões em memória, a menos que você configure `ofsweb.session_store`. O cookie não leva `Secure`.
- Formulários só em `application/x-www-form-urlencoded`: sem envio de arquivos. Não passou por revisão de segurança independente.

## Testes

```bash
bash pacotes/ofsweb-app/tests/run.sh
```

## Dependências

Pacotes: `csrf`, `form-urlencoded`, `ofsweb`, `templates`.
