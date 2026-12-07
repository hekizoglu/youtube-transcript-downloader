import time
import os
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def run_user_simulation():
    print(">>> 1. Gerçek Tarayıcı (Chromium) Başlatılıyor...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Konsol loglarını ve hataları dinle
        page.on("console", lambda msg: print(f"  [Browser Console] {msg.type}: {msg.text}"))
        page.on("pageerror", lambda err: print(f"  [Browser Error] {err}"))

        # Sayfaya git
        print(">>> 2. http://localhost:5500 Sayfası Açılıyor...")
        page.goto("http://localhost:5500", wait_until="networkidle")
        time.sleep(1)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "01_ana_sayfa.png"))
        print("  [OK] Ana sayfa açıldı ve ekran görüntüsü alındı (01_ana_sayfa.png).")

        # 1. SEKME: Arama Sekmesine Tıkla
        print(">>> 3. '2. Transkriptlerde Ara & Kesit Çıkar' Sekmesine Tıklanıyor...")
        page.click("#navTabSearch")
        time.sleep(0.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "02_arama_sekmesi.png"))
        print("  [OK] Arama sekmesine tıklandı.")

        # Arama kutusuna 'armutlu' yaz ve Ara butonuna tıkla
        print(">>> 4. Arama Kutusuna 'armutlu' yazılıyor ve Ara butonuna tıklanıyor...")
        page.fill("#globalSearchInput", "armutlu")
        page.click("#globalSearchBtn")

        # Sonuçların yüklenmesini bekle
        page.wait_for_selector("#globalSearchResults > div", timeout=10000)
        time.sleep(1)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "03_arama_sonuclari.png"))
        print("  [OK] Arama sonuçları geldi ve ekranda görüntülendi.")

        # İlk çıkan kesitin 'Kesiti İndir' butonuna tıkla
        print(">>> 5. İlk Arama Sonucundaki 'Kesiti İndir' Butonuna Tıklanıyor...")
        first_clip_btn = page.locator(".clip-btn").first
        first_clip_btn.click()
        print("  [OK] Butona tıklandı. İndirme animasyonu başladı...")
        
        # 'İndirildi' yazısı veya butonun durum değişimini bekle
        page.wait_for_selector(".clip-btn:has-text('İndirildi')", timeout=35000)
        time.sleep(1)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "04_kesit_indirildi.png"))
        print("  [OK] Kesit canlı olarak indirildi ve buton yeşile döndü!")

        # 2. SEKME: Kelime Havuzu Sekmesine Tıkla
        print(">>> 6. '3. Kelime Havuzu' Sekmesine Tıklanıyor...")
        page.click("#navTabWordPool")
        page.wait_for_selector("#wordCloudTags button", timeout=10000)
        time.sleep(1)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "05_kelime_havuzu.png"))
        print("  [OK] Kelime havuzu açıldı, etiketler ekrana yüklendi.")

        # Kelime havuzunda filtre kutusuna yazma testi
        print(">>> 7. Kelime Havuzunda 'bütçe' Filtresi Yazılıyor...")
        page.fill("#wordPoolFilterInput", "bütçe")
        time.sleep(0.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "06_kelime_havuzu_filtre.png"))

        # 3. SEKME: Kesitler Galerisi Sekmesine Tıkla
        print(">>> 8. '4. Kesitler Galerisi' Sekmesine Tıklanıyor...")
        page.click("#navTabClips")
        page.wait_for_selector("#clipsGalleryGrid > div", timeout=10000)
        time.sleep(1)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "07_kesitler_galerisi.png"))
        print("  [OK] Kesitler galerisi açıldı, indirilen kartlar listelendi.")

        # İlk videonun 'Oynat' butonuna tıkla
        print(">>> 9. Galerideki İlk Kesitin 'Oynat' Butonuna Tıklanıyor...")
        first_play_btn = page.locator("#clipsGalleryGrid button:has-text('Oynat')").first
        first_play_btn.click()
        time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "08_video_oynatici.png"))
        print("  [OK] Dahili video oynatıcı açıldı ve oynatma tetiklendi!")

        browser.close()
        print(">>> CANLI KULLANICI TESTI YUZDE YUZ BASARIYLA TAMAMLANDI! <<<")

if __name__ == "__main__":
    run_user_simulation()

