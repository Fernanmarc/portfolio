from playwright.sync_api import sync_playwright

SITES = {
    'primeiro': 'https://www.kalunga.com.br/hotsite/nupay',
    'segundo-site': 'https://www.kalunga.com.br/hotsite/papelaria-fofa',
    'terceiro-site': 'https://www.kalunga.com.br/hotsite/blokinho',
    'quarto-site': 'https://www.kalunga.com.br/hotsite/capsulas-de-cafe',
    'quinto-site': 'https://www.kalunga.com.br/hotsite/quinzena-do-cliente',
    'sexto-site': 'https://www.kalunga.com.br/hotsite/corinthians',
    'setimo-site': 'https://www.kalunga.com.br/hotsite/meu-hobby-e-colorir',
}

with sync_playwright() as p:
    # mude para headless=True se quiser rodar sem abrir a janela do navegador
    navegador = p.chromium.launch(headless=False)

    for nome, url in SITES.items():
        pagina = navegador.new_page(viewport={'width': 1366, 'height': 768})
        try:
            print(f'Acessando {nome}...')
            pagina.goto(url, wait_until='domcontentloaded', timeout=60000)
            pagina.wait_for_timeout(4000)

            # Rola automaticamente até o fim real da página
            altura_anterior = 0
            while True:
                pagina.evaluate('window.scrollBy(0, 700)')
                pagina.wait_for_timeout(300)

                # Verifica se já chegou no final da página
                posicao_atual = pagina.evaluate('window.scrollY + window.innerHeight')
                altura_total = pagina.evaluate('document.body.scrollHeight')

                if posicao_atual >= altura_total:
                    # Espera um pouco caso o site carregue mais conteúdo ao chegar no fim
                    pagina.wait_for_timeout(1000)
                    nova_altura = pagina.evaluate('document.body.scrollHeight')
                    if nova_altura == altura_total and altura_total == altura_anterior:
                        break
                    altura_anterior = altura_total

            # Volta para o topo e aguarda 1s antes de tirar o print
            pagina.evaluate('window.scrollTo(0, 0)')
            pagina.wait_for_timeout(1000)

            arquivo = f'{nome}.jpg'
            pagina.screenshot(path=arquivo, full_page=True, type='jpeg', quality=85)
            print(f'OK! Salvo como: {arquivo}')

        except Exception as erro:
            print(f'Falhou ({nome}):', erro)
        finally:
            pagina.close()

    navegador.close()