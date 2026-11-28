"""Abre o Chrome do monitor para você entrar na sua conta do programa.

Uso:  python -m milhas.login qatar_avios
Faça o login normalmente (inclusive captcha/código por e-mail) e feche a janela.
O login fica salvo em milhas/perfil_navegador/<programa> (só no seu computador).
"""
import sys

from .coletores.navegador import abrir_contexto

URLS = {
    "qatar_avios": "https://www.qatarairways.com/pt-br/Privilege-Club/loginpage.html",
    "smiles": "https://www.smiles.com.br/login",
    "latam_pass": "https://latampass.latam.com/pt_br/",
    "azul": "https://www.voeazul.com.br/br/pt/programa-fidelidade",
    "flying_blue": "https://wwws.airfrance.com.br/profile",
    "aadvantage": "https://www.aa.com/loyalty/login",
}


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in URLS:
        print("Uso: python -m milhas.login <programa>\nProgramas:", ", ".join(URLS))
        sys.exit(1)
    prog = sys.argv[1]
    pw, ctx = abrir_contexto(prog)
    pag = ctx.pages[0] if ctx.pages else ctx.new_page()
    pag.goto(URLS[prog])
    print("Faça o login na janela do Chrome e depois FECHE a janela.")
    try:
        pag.wait_for_event("close", timeout=0)
    finally:
        ctx.close()
        pw.stop()
    print("Login salvo.")


if __name__ == "__main__":
    main()
