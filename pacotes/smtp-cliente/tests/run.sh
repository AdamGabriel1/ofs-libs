#!/usr/bin/env bash
# Suite do smtp_cliente. Criterio por test_*.ofs (suite_padrao_tests): exit 0, nenhuma linha
# FAIL e pelo menos uma linha PASS. Sem internet: servidor SMTP falso em OFS (plano, dois
# sabores: normal e saudacao 554) e servidor SMTP com STARTTLS/AUTH em Python (cert
# autoassinado novo em diretorio temporario; a segunda CA, estranha, serve o teste negativo
# de handshake). Liga o TLS com OpenSSL do sistema, como o https-cliente.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libssl.so.3:libcrypto.so.3}"
fail=0

tmp="$(mktemp -d)"
pids=""
cleanup() {
    for p in $pids; do kill "$p" 2>/dev/null; done
    rm -rf "$tmp"
}
trap cleanup EXIT

porta_livre() {
    for _ in $(seq 1 50); do
        p=$(( 20000 + RANDOM % 30000 ))
        if ! (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null; then echo "$p"; return; fi
    done
    echo ""
}

# certificado do servidor TLS e um certificado estranho (CA que nao assina nada)
openssl req -x509 -newkey rsa:2048 -nodes -keyout "$tmp/chave.pem" -out "$tmp/cert.pem" -days 1 \
    -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" >/dev/null 2>&1 \
    || { echo "FAIL smtp tls cert (openssl req)"; exit 1; }
openssl req -x509 -newkey rsa:2048 -nodes -keyout "$tmp/chave2.pem" -out "$tmp/estranho.pem" -days 1 \
    -subj "/CN=outro" >/dev/null 2>&1 \
    || { echo "FAIL smtp tls cert estranho (openssl req)"; exit 1; }

porta_plana="$(porta_livre)"
porta_recusa="$(porta_livre)"
python3 -I "$here/servidor_smtp_tls.py" "$tmp/cert.pem" "$tmp/chave.pem" > "$tmp/porta_tls" &
pids="$pids $!"
SMTP_FALSO_PORTA=$porta_plana SMTP_FALSO_RECUSA= ofs run "$here/servidor_falso.ofs" > /dev/null 2>&1 &
pids="$pids $!"
SMTP_FALSO_PORTA=$porta_recusa SMTP_FALSO_RECUSA=1 ofs run "$here/servidor_falso.ofs" > /dev/null 2>&1 &
pids="$pids $!"

# espera os tres subirem
pronto=0
for _ in $(seq 1 120); do
    if (exec 3<>/dev/tcp/127.0.0.1/$porta_plana) 2>/dev/null; then
        if (exec 3<>/dev/tcp/127.0.0.1/$porta_recusa) 2>/dev/null; then
            if [ -s "$tmp/porta_tls" ] && (exec 3<>/dev/tcp/127.0.0.1/"$(cat "$tmp/porta_tls")") 2>/dev/null; then
                pronto=1; break
            fi
        fi
    fi
    sleep 1
done
if [ $pronto -ne 1 ]; then
    echo "FAIL servidores de teste nao subiram"
    exit 1
fi

export SMTP_FALSO_PORTA=$porta_plana
export SMTP_FALSO_RECUSA_PORTA=$porta_recusa
export SMTP_TLS_PORTA="$(cat "$tmp/porta_tls")"
export SMTP_TLS_CA="$tmp/cert.pem"
export SMTP_TLS_CA_ERRADO="$tmp/estranho.pem"

(cd "$here" && suite_padrao_tests "$here") || fail=1
exit $fail
