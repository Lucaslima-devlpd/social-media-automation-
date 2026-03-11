from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys # IMPORTANTE: Para usar o teclado
import time
import random
import os

def iniciar_bot_badoo_teclado():
    usuario_windows = os.getlogin()
    options = Options()
    
    # Usando seu perfil real para não ser bloqueado pelo Google
    caminho_perfil = f"user-data-dir=C:\\Users\\{usuario_windows}\\AppData\\Local\\Google\\Chrome\\User Data"
    options.add_argument(caminho_perfil)
    options.add_argument("--profile-directory=Default")
    options.add_experimental_option("detach", True)
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://badoo.com/encounters")

    print("\n🚀 Navegador pronto!")
    input("👉 Quando estiver na tela de Encontros, aperte ENTER aqui no VS Code...")

    likes_contagem = 0

    while True:
        try:
            # Seleciona o 'corpo' da página para enviar o comando de teclado
            corpo_da_pagina = driver.find_element(By.TAG_NAME, 'body')
            
            # Aperta a tecla '1' (atalho do Badoo para curtir)
            corpo_da_pagina.send_keys("1")
            
            likes_contagem += 1
            print(f"❤️ Like nº {likes_contagem} enviado via teclado!")

            # Pausa aleatória entre 2 e 5 segundos
            time.sleep(random.uniform(2.5, 5.0))

            # Pausa maior a cada 40 likes para parecer humano
            if likes_contagem % 40 == 0:
                print("☕ Pausa de 10 min para descansar a conta...")
                time.sleep(600)

        except Exception as e:
            print("⚠️ Erro ou pop-up na tela. Atualizando...")
            driver.refresh()
            time.sleep(5)

if __name__ == "__main__":
    iniciar_bot_badoo_teclado()