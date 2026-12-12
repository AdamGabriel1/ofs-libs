#!/usr/bin/env bash
# Suite do env. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# Variavel de sistema usada por test_env.ofs (precedencia sobre o arquivo).
export ENV_TESTE_SISTEMA="sistema"
# Variavel de sistema definida e vazia: vence o arquivo mesmo sendo "".
export ENV_TESTE_VAZIO=""
# Dependencia [deps] ini: sem pacote instalado, aponta para a copia do repositorio.
export OFS_LIB_PATH="$here/../../ini/lib${OFS_LIB_PATH:+:$OFS_LIB_PATH}"
suite_padrao_tests "$here"
