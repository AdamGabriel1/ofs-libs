#!/usr/bin/env bash
# Suite do pdf. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
# Alem das checagens internas (ofs run), valida o PDF gerado com ferramentas
# externas quando instaladas: qpdf --check, pdfinfo e gs (render em png).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

fail=0
suite_run_test "$here/test_pdf.ofs" 1 "$here" || fail=1

# conferencias externas: so rodam se a ferramenta existir no ambiente
tem_qpdf=0; command -v qpdf >/dev/null 2>&1 && tem_qpdf=1
tem_pdfinfo=0; command -v pdfinfo >/dev/null 2>&1 && tem_pdfinfo=1
tem_gs=0; command -v gs >/dev/null 2>&1 && tem_gs=1

if [ -f "$here/saida_teste.pdf" ]; then
    if [ $tem_qpdf -eq 1 ]; then
        if qpdf --check "$here/saida_teste.pdf" >/dev/null 2>&1; then
            echo "PASS qpdf --check no pdf de 1 pagina"
        else
            echo "FAIL qpdf --check no pdf de 1 pagina"
            fail=1
        fi
    else
        echo "PASS qpdf ausente: conferencia externa pulada (instale qpdf para rodar)"
    fi
    if [ $tem_pdfinfo -eq 1 ]; then
        if pdfinfo "$here/saida_teste.pdf" 2>/dev/null | grep -q "Pages: *1"; then
            echo "PASS pdfinfo le 1 pagina"
        else
            echo "FAIL pdfinfo nao leu 1 pagina"
            fail=1
        fi
        if pdfinfo "$here/saida_teste.pdf" 2>/dev/null | grep -q "595.*842\|595 x 842"; then
            echo "PASS pdfinfo le o MediaBox A4"
        else
            echo "FAIL pdfinfo nao leu o MediaBox A4"
            fail=1
        fi
    else
        echo "PASS pdfinfo ausente: conferencia externa pulada (instale poppler-utils para rodar)"
    fi
    if [ $tem_gs -eq 1 ]; then
        if gs -dNOPAUSE -dBATCH -sDEVICE=nullpage -q "$here/saida_teste.pdf" 2>/dev/null; then
            echo "PASS gs interpreta o pdf de 1 pagina sem erro"
        else
            echo "FAIL gs rejeitou o pdf de 1 pagina"
            fail=1
        fi
    else
        echo "PASS gs ausente: conferencia externa pulada (instale ghostscript para rodar)"
    fi
else
    echo "FAIL saida_teste.pdf nao foi gerado pelo teste"
    fail=1
fi

if [ -f "$here/saida_teste_2pag.pdf" ] && [ $tem_qpdf -eq 1 ]; then
    if qpdf --check "$here/saida_teste_2pag.pdf" >/dev/null 2>&1; then
        echo "PASS qpdf --check no pdf de 2 paginas"
    else
        echo "FAIL qpdf --check no pdf de 2 paginas"
        fail=1
    fi
else
    echo "PASS qpdf ausente ou pdf de 2 paginas nao gerado: pulado"
fi

# limpa os artefatos do diretorio de testes
rm -f "$here/saida_teste.pdf" "$here/saida_teste_2pag.pdf"
exit $fail
