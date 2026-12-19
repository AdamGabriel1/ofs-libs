#!/usr/bin/env bash
# Sincroniza o espelho pacotes/ofsweb/ com o repositorio canonico ofsweb/.
#
# Uso:
#   tools/sincroniza_ofsweb.sh            copia lib/, examples/ e tests/ do canonico para o espelho
#   tools/sincroniza_ofsweb.sh --check    nao altera nada; sai com 1 se o espelho estiver defasado
#
# CANONICO: pasta ofsweb/ (padrao: ../ofsweb em relacao a ofs-libs/). Outra pasta: OFSWEB_CANONICO=/caminho.
# O espelho nao se edita: mude no canonico e rode este script.
#
# Unica transformacao: o attach do pacote regex. No canonico o caminho e
# ../../ofs-libs/pacotes/regex (a partir de ofsweb/lib); no espelho e ../../regex.
set -euo pipefail

raiz_libs="$(cd "$(dirname "$0")/.." && pwd)"
canonico="${OFSWEB_CANONICO:-$raiz_libs/../ofsweb}"
espelho="$raiz_libs/pacotes/ofsweb"
pastas=(lib examples tests)

modo=sincroniza
if [[ "${1:-}" == "--check" ]]; then modo=check; fi

if [[ ! -f "$canonico/lib/ofsweb.ofs" ]]; then
  echo "erro: canonico nao encontrado em $canonico (defina OFSWEB_CANONICO)" >&2
  exit 2
fi

# Copia o canonico para uma pasta temporaria, ja com a transformacao aplicada.
prepara() {
  local destino="$1"
  for p in "${pastas[@]}"; do
    rsync -a --delete "$canonico/$p/" "$destino/$p/"
  done
  sed -i 's|\.\./\.\./ofs-libs/pacotes/regex/lib/regex\.ofs|../../regex/lib/regex.ofs|' "$destino/lib/ofsweb.ofs"
  if grep -q 'ofs-libs/pacotes/regex' "$destino/lib/ofsweb.ofs"; then
    echo "erro: caminho do regex nao foi reescrito" >&2
    exit 3
  fi
}

if [[ "$modo" == check ]]; then
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  prepara "$tmp"
  defasado=0
  for p in "${pastas[@]}"; do
    if ! diff -rq "$tmp/$p" "$espelho/$p" >/dev/null 2>&1; then
      echo "DEFASADO: $p"; diff -rq "$tmp/$p" "$espelho/$p" || true; defasado=1
    fi
  done
  if [[ $defasado -eq 0 ]]; then echo "espelho em dia com $canonico"; exit 0; fi
  exit 1
fi

prepara "$espelho"
echo "espelho atualizado a partir de $canonico"
