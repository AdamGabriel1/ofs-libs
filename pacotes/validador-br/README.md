# validador-br

Valida e formata CPF, CNPJ (numérico e alfanumérico), CEP e chave Pix, dizendo **por que** a entrada foi recusada. Também gera CPF e CNPJ fictícios para testes.

> **Atenção:** formato e dígitos certos não provam que o documento existe, a quem pertence nem que está regular na Receita Federal ou na SEFAZ. Este pacote não faz nenhuma consulta: ele só confere a estrutura.

## Instalação

```bash
ofs quarry add validador-br
```

O Quarry instala junto o `docs-br` e o `pix`. O comando passa a funcionar depois que a versão for publicada no registro.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {validador_br}`.

```ofs
attach {F:../lib/validador_br.ofs}

core main() {
    forge r: DocRes = formatar_cnpj("12abc34501de35");
    if (r.ok) { echo(r.valor); }                         // 12.ABC.345/01DE-35

    r = validar_cpf("111.111.111-11");
    if (!r.ok) { echo(r.erro); }                         // CPF com todos os dígitos iguais

    echo(formatar_cep("01310100").valor);                // 01310-100
    echo(validar_chave_pix("ana@exemplo.com.br").tipo);  // email

    // Somente para testes, nunca para uso real.
    echo(validar_cpf(gerar_cpf_teste()).ok);             // true
}
```

## API

Toda validação devolve um `DocRes` e nunca lança erro:

```ofs
monolith DocRes { ok: bool  erro: obsidian  tipo: obsidian  valor: obsidian }
```

- `ok` verdadeiro: `valor` traz o documento e `tipo` diz qual é (`cpf`, `cnpj`, `cep`, `telefone`, `email` ou `aleatoria`).
- `ok` falso: `erro` traz o motivo, em português; `tipo` e `valor` ficam vazios.

| Função | O que faz |
|---|---|
| `validar_cpf(s)` | CPF com ou sem máscara. Recusa sequências repetidas. `valor` sai só com os 11 dígitos. |
| `formatar_cpf(s)` | Valida e devolve `000.000.000-00`. |
| `validar_cnpj(s)` | CNPJ numérico ou alfanumérico, com ou sem máscara. Letras minúsculas viram maiúsculas. |
| `formatar_cnpj(s)` | Valida e devolve `00.000.000/0000-00`. |
| `validar_cep(s)` | CEP com 8 dígitos, com ou sem hífen. Não consulta os Correios. |
| `formatar_cep(s)` | Valida e devolve `00000-000`. |
| `validar_chave_pix(s)` | CPF e CNPJ sem máscara, telefone com `+55`, e-mail e chave aleatória (UUID v4) em minúsculas. |
| `gerar_cpf_teste() -> obsidian` | CPF fictício, sem máscara. **Somente para testes.** |
| `gerar_cnpj_teste(alfanumerico = false) -> obsidian` | CNPJ fictício, sem máscara. **Somente para testes.** |

### Entrada nula ou de outro tipo

Entrada nula ou vazia volta com `ok` falso. Já o tipo errado depende da linguagem: o OFS converte número e bool em texto antes de chamar a função e só avisa na compilação em casos como o de um array. O texto convertido é validado normalmente. **Guarde documentos como texto:** um número inteiro perde os zeros à esquerda.

### Gerador: só para testes, nunca para uso real

Os números gerados têm dígitos verificadores certos, mas são sorteados. Um CPF gerado **pode coincidir com o de uma pessoa**: não use em cadastro, compra, contrato ou consulta. O CNPJ sai sempre com a ordem `0000` (a matriz usa `0001`) para reduzir a chance de coincidir com uma empresa.

Para repetir a mesma sequência em um teste, chame `random.seed(42)` antes.

## Regras do CNPJ alfanumérico

- As 12 primeiras posições aceitam 0-9 e A-Z; os 2 dígitos verificadores são sempre numéricos. As primeiras inscrições nesse formato são de julho de 2026, e os CNPJs numéricos continuam valendo.
- Cada caractere vale o código ASCII menos 48. O cálculo é módulo 11, com pesos de 2 a 9 da direita para a esquerda; resto 0 ou 1 dá dígito 0.
- Fontes: [perguntas e respostas da Receita Federal](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/cnpj/cnpj-alfanumerico.pdf) (IN RFB 2.229/2024) e [cálculo dos dígitos, do Serpro](https://serpro.gov.br/menu/noticias/videos/calculodvcnpjalfanaumerico.pdf). O exemplo oficial, `12.ABC.345/01DE-35`, está nos testes.

## Fora do MVP

| O que | Por quê |
|---|---|
| `validar_ie_am` | O [roteiro publicado no Sintegra](http://www.sintegra.gov.br/Cad_Estados/cad_AM.html) traz a regra, mas ela não foi encontrada em uma página da própria SEFAZ-AM (busca de 29/12/2026). Se o roteiro do Sintegra bastar para você, use `ie_valida("AM", ie)`, do pacote `inscricao-estadual`. |
| Consulta de existência ou situação | O pacote não faz chamadas de rede. |
| Combinações de letras vetadas no CNPJ | A Receita diz que vai evitar algumas, mas não publica a lista. |
| PIS, título de eleitor, placa, boleto | Já existem em `pis-titulo`, `placa` e `boleto`. |

## Limites

- A pontuação é retirada sem conferir a posição: `5-2998224725` é aceito como CPF.
- O telefone da chave Pix é conferido pelo tamanho e pelo `+55`, sem validar o DDD. O e-mail passa por uma checagem simples. As duas regras vêm do pacote `pix`.

## Testes

```bash
bash pacotes/validador-br/tests/run.sh
```

## Dependências

Pacotes: `docs-br` (dígitos e máscaras) e `pix` (tipo da chave). Da biblioteca padrão: `random`, só no gerador.

O pacote `uuid` não é usado porque `uuid_valida` também aceita a versão 7.

## Licença

Apache 2.0, a mesma do ofs-libs (`LICENSE`).
