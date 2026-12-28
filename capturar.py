# Grava uma captura da página inteira de cada site.
# Instalar (uma vez):  pip install playwright   e depois   playwright install chromium
# Rodar:               python capturar.py
from playwright.sync_api import sync_playwright

SITES = {
    'captura': 'https://www.kalunga.com.br/hotsite/volta-as-aulas',
    # 'outro-projeto': 'https://...',
}

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=False)
    for nome, url in SITES.items():
        pagina = navegador.new_page(viewport={'width': 1366, 'height': 768})
        try:
            pagina.goto(url, wait_until='domcontentloaded', timeout=60000)
            pagina.wait_for_timeout(4000)
            for _ in range(30):  # rola para carregar as imagens
                pagina.mouse.wheel(0, 700)
                pagina.wait_for_timeout(300)
            pagina.evaluate('window.scrollTo(0, 0)')
            pagina.wait_for_timeout(1000)
            pagina.screenshot(path=f'{nome}.jpg', full_page=True, type='jpeg', quality=85)
            print('OK', nome)
        except Exception as erro:
            print('Falhou', nome, erro)
        pagina.close()
    navegador.close()
