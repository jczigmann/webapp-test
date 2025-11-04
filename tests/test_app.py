from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
import unittest
import time


class TestApp(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        chrome_options = Options()
        
        # OPTIONS CRITIQUES POUR WSL
        chrome_options.add_argument("--headless=new")  # Mode sans interface
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-software-rasterizer")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--remote-debugging-port=9222")
        chrome_options.binary_location = "/snap/bin/chromium"  # ou "/usr/bin/chromium-browser"
        
        service = Service(
            ChromeDriverManager(chrome_type=ChromeType.CHROMIUM).install()
        )
        
        cls.driver = webdriver.Chrome(service=service, options=chrome_options)
        cls.driver.implicitly_wait(10)
    
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
    
    def test_formulaire(self):
        driver = self.driver
        
        print("\n🔍 Navigation vers http://127.0.0.1:5000/")
        driver.get("http://127.0.0.1:5000/")
        
        time.sleep(2)
        print(f"✓ Page chargée: {driver.title}")
        print(f"✓ URL: {driver.current_url}")
        
        # Faire une capture d'écran pour vérifier
        driver.save_screenshot("/tmp/test_page.png")
        print("✓ Screenshot sauvegardé: /tmp/test_page.png")
        
        champ_nom = driver.find_element(By.NAME, "nom")
        champ_nom.clear()
        champ_nom.send_keys("Jean-Charles")
        print("✓ Texte saisi dans le champ")
        
        bouton = driver.find_element(By.XPATH, "//button[text()='Envoyer']")
        bouton.click()
        print("✓ Bouton cliqué")
        
        time.sleep(2)
        driver.save_screenshot("/tmp/test_result.png")
        print("✓ Screenshot résultat: /tmp/test_result.png")
        print(f"✓ URL finale: {driver.current_url}")


if __name__ == '__main__':
    unittest.main(verbosity=2)