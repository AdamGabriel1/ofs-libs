# scrypt

Guarda e confere senhas com scrypt (RFC 7914). Exige muita memória por tentativa, o que encarece o ataque com placas de vídeo. A conta é do OpenSSL e leva frações de segundo; o PBKDF2 do pacote `senha` leva minutos.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Em um projeto com o pacote instalado, troque os
`attach` por `attach {scrypt}`.

```ofs
attach {F:../lib/scrypt.ofs}

core main() {
    // no cadastro: guarde este texto no banco
    forge guardado: obsidian = scrypt_guarda("cavalo bateria grampo");
    // no login
    echo(scrypt_confere("cavalo bateria grampo", guardado));    // true
    echo(scrypt_confere("outra senha", guardado));              // false
    // depois de um login certo, atualize se os parametros mudaram
    echo(scrypt_refazer(guardado));                             // false
}
```

Precisa do OpenSSL 3 do sistema: `export OFS_LINK_LIBS="-lcrypto"` e `OFS_FFI_LIBS="libcrypto.so.3"`.

O texto guardado tem o formato `$scrypt$ln=17,r=8,p=1$sal$hash`, com base64 sem `=`. A suíte confere os vetores da RFC 7914 e um texto gerado pelo `hashlib.scrypt` do Python.

## API

| Função | O que faz |
|---|---|
| `scrypt_deriva(senha: obsidian, sal: obsidian, tamanho: stone, ln: stone = 17, r: stone = 8, p: stone = 1) -> obsidian` | Deriva `tamanho` bytes, em hexadecimal, de uma senha e um sal em texto. Para cifrar com senha, por exemplo; para guardar senhas use scrypt_guarda. |
| `scrypt_guarda(senha: obsidian, ln: stone = 17, r: stone = 8, p: stone = 1) -> obsidian` | Texto para guardar no banco, com sal novo de 16 bytes. Os parametros padrao usam 128 MiB por conta. |
| `scrypt_confere(senha: obsidian, guardado: obsidian) -> bool` | true se a senha for a que gerou o texto guardado. Texto malformado ou com parametros abusivos da false. |
| `scrypt_refazer(guardado: obsidian, ln: stone = 17, r: stone = 8, p: stone = 1) -> bool` | true se o texto guardado usa outros parametros: depois de um login certo, guarde de novo. |

## Limites

- Cada conta com os parâmetros padrão usa 128 MiB: limite quantos logins rodam ao mesmo tempo (pacote `ratelimit`).
- Teto de 256 MiB por conta. Um texto guardado que peça mais é recusado.
- A senha é usada como veio, em bytes UTF-8, até o primeiro byte NUL. Normalize antes (pacote `normalizacao-unicode`) se os usuários digitam acentos em sistemas diferentes.
- Não lê textos do pacote `senha` nem de bcrypt ou Argon2.

## Testes

```bash
bash pacotes/scrypt/tests/run.sh
```

## Dependências

`codificacao`.
