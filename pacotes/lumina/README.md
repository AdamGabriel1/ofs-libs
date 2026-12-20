# lumina

Lexer, parser, máquina virtual e ferramentas do Lumina, escritos em OFS. Unifica os antigos `lumina-lex-vm` e `lumina-parser`, que tinham uma cópia idêntica do lexer.

- `lib/lumina_lex.ofs`: lexer.
- `lib/lumina_parse.ofs`: parser (usa o lexer).
- `lib/lumavm.ofs`: máquina virtual de pilha.
- `tools/lexdump.ofs` e `tools/ast_dump.ofs`: imprimem tokens e a árvore de um arquivo `.lm`.
- `GRAMATICA.md`: gramática e escopo do parser.

## Testes

    bash tests/run.sh                                  # VM sempre; paridade só com LUMINA_DIR
    LUMINA_DIR=/caminho/Lumina bash tests/run.sh      # roda tudo

- `tests/run_vm.sh`: regressão da VM (`tests/vm_casos.ofs` contra `tests/expected_vm.txt`).
- `tests/paridade_lex.sh`: compara o lexer com o lexer Python do Lumina, em `tests/casos/` e no próprio Lumina.
- `tests/paridade_parse.sh`: compara o parser com o parser Python, em `tests/casos_parser/`.

Sem `LUMINA_DIR`, as paridades são puladas com aviso, e o exit code continua 0. Para checar de verdade, defina `LUMINA_DIR`.

## Licença

Apache-2.0. Veja `LICENSE`.
