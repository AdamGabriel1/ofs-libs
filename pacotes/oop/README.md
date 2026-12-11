# oop

Padrões de POO para OFS, emulados sobre os recursos reais da linguagem (`monolith`, `impl`, `habit`, `geode`). A OFS não tem `class`, herança, visibilidade nem sobrecarga; este pacote mostra como chegar perto do que Python faz, e onde não chega.

Compilador testado: `ofs` v3.0.0 (`build`). `ofs run` reescreve arquivos sem `;`, por isso os arquivos aqui usam `;`.

## Como usar

```ofs
attach {F:caminho/para/oop/lib/oop.ofs}
```

## Python → OFS: suportado / parcial / não suportado

| Python | OFS | Status | Evidência |
|---|---|---|---|
| `class A:` com campos | `monolith A { ... }` | suportado | `Ponto` (teste) |
| `def __init__(self, x)` | `impl A { vein new(x: stone) -> A { forge a: A; ...; return a; } }` | suportado | `Ponto.new`, `Animal.new` |
| métodos de instância | `impl A { vein m(self) -> T { ... } }`, chamada `a.m()` | suportado | `desloca`, `falar` |
| `self.x = v` mutando o objeto | `self.x = v;` dentro de método | suportado | `desloca` muta `p.x` |
| `class B(A)` herança | campo `base: A` + métodos que delegam | parcial | `Cao` (teste). Não é herança: sem `isinstance`, sem polimorfismo por tipo base |
| `super().m()` | `self.base.m()` | parcial | `Cao.falar` |
| `interface` / ABC | `habit` + `impl Habit for T` | suportado (estático) | `descreve<T: Forma>` (teste) |
| `Iterable[Forma]` / despacho dinâmico | `habit` como tipo de parâmetro ou de `Array` | não suportado | build falha: `use of undefined value '@__ofs_err_pending'` |
| `@decorator` | função `vein` que recebe e devolve `geode` | suportado | `decora_dobro`, `decora_soma` (teste) |
| `def f()` como closure com captura | `geode (x: stone) -> stone { ... }`, captura por valor | suportado | teste de captura |
| `yield` / gerador | struct de estado + `proximo()` | parcial | `Gerador` (teste). Sem `yield`, sem pausa automática |
| sobrecarga de `def` | nomes diferentes | não suportado | o compilador aceita nome duplicado e escolhe errado em silêncio |
| visibilidade `_privado` | convenção `_` | parcial | sem enforcement |
| métodos mágicos (`__str__`, `__eq__`, `__add__`) | — | não suportado | sem sobrecarga de operador |
| `@property` | campo direto | não suportado | — |
| metaclasses | — | não suportado | ver abaixo |
| `None` atributo de lista | `Array<T>` nulo até `forge` com tipo | parcial | `Array` de campo fica nulo |

## Detalhes por recurso

### Classes
Construtor é a convenção `vein new(...)` dentro de `impl`: `forge a: A;`, preenche os campos, `return a;`. Não existe sintaxe de construtor. Campos `Array<T>` ficam nulos ao criar o objeto, então inicialize-os no `new`.

### Herança por composição
Não é herança real. O filho guarda o pai num campo e repassa os métodos. Override é método novo no filho que chama `self.base.m()`. Um `Cao` não pode ser passado onde se espera um `Animal`.

### Interfaces
`habit` com `impl Habit for T`. O despacho testado é estático: `vein f<T: Forma>(x: T)` com o tipo concreto. Usar `habit` como tipo de parâmetro (`vein f(x: Forma)`) ou dentro de `Array<Forma>` não compila no `build` (verificado com `vein descreve(f: Forma)` e `forge f: Forma = r;`). Atenção: `ofs run` aceita esse código e executa sem erro; a falha aparece só em `ofs build`. Não use `ofs run` como prova de que o padrão funciona.

### Decorators
Funções que recebem um `vein(stone) -> stone` e devolvem um `geode`. Verificado: `geode` passado como argumento, devolvido de função e capturando outro valor. Decorators sobre métodos de `impl` não foram testados.

### Geradores
`monolith` com estado (`atual`, `fim`, `passo`), `tem_mais()` e `proximo()`. O consumidor faz `while (g.tem_mais())`. Mutação de `self` dentro de método persiste.

### Metaclasses: não implementadas
Metaclasses em Python controlam a criação de classes (`type.__new__`, `__init_subclass__`, `__call__`). Isso exige que o compilador trate a própria definição de tipo como valor, com hooks na criação de `monolith`, `impl` e no despacho de métodos. Uma biblioteca só pode emular isso com código gerado fora da linguagem. Por isso este pacote não traz metaclasses: exigem suporte do compilador.

## Limitações conhecidas

- **Cópia de `monolith` em `Array`.** O teste de aliasing mostrou comportamento misto, diferente do que a pesquisa previa. `ofs_array_push(arr, c)` guarda referência: depois de `c.v = 7`, `arr[0].v` vale `7`. Mas `forge x = arr[0]; x.v = 5;` não altera o elemento. Ou seja, escrita pelo original aparece no array e leitura copia. Não confie em nenhum dos dois lados: guarde o objeto só num lugar.
- **Ponteiros** não foram verificados neste pacote. Não use o pacote para estado compartilhado por ponteiro.
- **Nomes.** `oop.ofs` define tipos de exemplo (`Ponto`, `Animal`, `Cao`, `Forma`, `Retangulo`, `Quadrado`, `Gerador`). Renomeie ou não importe se colidirem.
- **Sobrecarga.** Nomes duplicados não dão erro; a chamada escolhe errado. Nunca duplique nomes de função.

## Testes

```
bash tests/run.sh
```
