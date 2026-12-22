# vcard

Lê contatos vCard 3.0 e 4.0 e escreve em 3.0, o formato mais aceito por celulares e agendas. Cuida de escape, linhas dobradas e grupos (`item1.EMAIL`).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {vcard}`.

```ofs
attach {F:../lib/vcard.ofs}

core main() {
    forge c: Contato = vcard_novo("Ana Souza");
    vcard_poe(c.emails, "work", "ana@exemplo.com");
    vcard_poe(c.telefones, "cell", "+55 11 90000-0000");
    forge r: VcardRes = vcard_ler(vcard_escreve([c]));
    if (!r.ok) { echo(r.erro); return; }
    echo(r.contatos[0].nome + " <" + r.contatos[0].emails[0].valor + ">");
}
```

## API

| Função | O que faz |
|---|---|
| `vcard_novo(nome: obsidian) -> Contato` | Contato vazio com o nome de exibicao. Preencha os outros campos e use vcard_poe para e-mails, telefones, enderecos e URLs. |
| `vcard_poe(lista: Array<VcProp>, tipo: obsidian, valor: obsidian) -> void` | Acrescenta um valor a uma das listas do contato. `tipo` e "home", "work", "cell"... ou "". Endereco usa ";" entre caixa postal, complemento, rua, cidade, estado, CEP e pais. |
| `vcard_escreve(contatos: Array<Contato>) -> obsidian` | Escreve os contatos em vCard 3.0, o mais aceito por celulares e agendas (UTF-8, CRLF). |
| `vcard_ler(texto: obsidian) -> VcardRes` | Le um ou mais contatos (2.1 sem quoted-printable, 3.0 e 4.0). Propriedades que nao tem campo vao para `outros`, com o valor original. ok=false com linha malformada ou cartao sem fim. |

Tipos:

```ofs
monolith VcProp { nome: obsidian  tipo: obsidian  valor: obsidian }
monolith Contato { nome: obsidian  sobrenome: obsidian  prenome: obsidian  organizacao: obsidian  cargo: obsidian  aniversario: obsidian  nota: obsidian  emails: Array<VcProp>  telefones: Array<VcProp>  enderecos: Array<VcProp>  urls: Array<VcProp>  outros: Array<VcProp> }
monolith VcardRes { ok: bool  erro: obsidian  contatos: Array<Contato> }
```

## Limites

- Não decodifica quoted-printable (comum no vCard 2.1): devolve erro.
- Fotos e propriedades sem campo próprio ficam em `outros`, com o valor original.

## Testes

```bash
bash pacotes/vcard/tests/run.sh
```

## Dependências

Nenhum outro pacote.
