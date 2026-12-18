# Yasal sayfaları üretir: python yap.py  (içerik aşağıda; sayfalar depo köküne yazılır)
import html, pathlib

KOK = pathlib.Path(__file__).parent
TARIH_TR = "8 Aralık 2026"
TARIH_EN = "December 8, 2026"
EPOSTA = "alper_tokgoz_35@hotmail.com"
POSTA = f'<a href="mailto:{EPOSTA}">{EPOSTA}</a>'
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

STIL = """
:root{--bg:#f4efe6;--fg:#2a2620;--soluk:#6b6257;--vurgu:#8c2f1f;--cizgi:#d9cfbf}
@media (prefers-color-scheme:dark){:root{--bg:#1c1a17;--fg:#ece5d8;--soluk:#a89d8e;--vurgu:#e08a6f;--cizgi:#3a352e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 Georgia,'Times New Roman',serif}
main{max-width:720px;margin:0 auto;padding:32px 16px 64px}
h1{font-size:1.9em;margin:.2em 0}h2{font-size:1.2em;margin-top:1.8em;color:var(--vurgu)}
a{color:var(--vurgu)}.ust{font-size:.9em;color:var(--soluk)}nav{margin-bottom:24px;font-size:.95em}
nav a{margin-right:14px}li{margin:.3em 0}footer{margin-top:48px;border-top:1px solid var(--cizgi);padding-top:12px;font-size:.85em;color:var(--soluk)}
"""

def sayfa(dosya, dil, baslik, govde):
    nav_tr = '<a href="index.html">Kutsal Işık</a><a href="gizlilik.html">Gizlilik</a><a href="sartlar.html">Kullanım şartları</a><a href="destek.html">Destek</a><a href="privacy.html">English</a>'
    nav_en = '<a href="index.html">Kutsal Işık</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms of Use</a><a href="support.html">Support</a><a href="gizlilik.html">Türkçe</a>'
    nav = nav_tr if dil == "tr" else nav_en
    (KOK / dosya).write_text(f"""<!doctype html>
<html lang="{dil}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(baslik)} · Kutsal Işık</title><style>{STIL}</style></head>
<body><main><nav>{nav}</nav>
{govde}
<footer>Kutsal Işık · Vergil35</footer></main></body></html>
""", encoding="utf-8")

def bolumler(liste):
    out = []
    for h, icerik in liste:
        out.append(f"<h2>{h}</h2>")
        for p in icerik:
            if isinstance(p, list):
                out.append("<ul>" + "".join(f"<li>{x}</li>" for x in p) + "</ul>")
            else:
                out.append(f"<p>{p}</p>")
    return "\n".join(out)

# ---------------- Gizlilik (TR) ----------------
GIZLILIK_TR = [
    ("Topladığımız veriler", ["Hiçbir kişisel veri toplamıyoruz. Uygulamada hesap, kayıt, reklam, analiz ya da takip aracı yoktur. Sunucumuz yoktur; uygulama bize hiçbir bilgi göndermez."]),
    ("Cihazında kalan bilgiler", ["Aşağıdakiler yalnız senin cihazında saklanır ve bize ulaşmaz:", [
        "Okuma tercihlerin (çeviri, yazı boyutu, dil, din), yer imlerin ve notların.",
        "Ana ekran ve kilit ekranı araçlarının gösterdiği önümüzdeki günlerin ayetleri ile abonelik durumunun kısa bir özeti (araçlar uygulama kapalıyken de çalışsın diye).",
        "Bildirim ve hatırlatma saatlerin.",
    ], "Uygulamayı sildiğinde bu bilgiler de silinir. Fotoğraflar arşivine yalnız sen istediğinde duvar kâğıdı kaydedilir; uygulama fotoğraflarını okumaz."]),
    ("Satın almalar", ["Kutsal Işık Artı (aylık ya da yıllık abonelik veya tek seferlik ömür boyu satın alma) Apple App Store ya da Google Play üzerinden satın alınır. Ödeme bilgilerini biz görmeyiz ve saklamayız. Satın almanın geçerli olup olmadığı cihazında, mağazaya sorularak kontrol edilir. Apple ve Google'ın bu işlemlerde işlediği bilgiler kendi gizlilik politikalarına tabidir."]),
    ("Bildirimler", ["Günlük ayet ve özel gün hatırlatmaları isteğe bağlıdır ve tamamen cihazda zamanlanır. İzni istediğin zaman telefon ayarlarından kapatabilirsin."]),
    ("Çocuklar", ["Uygulama çocuklar dahil kimseden kişisel veri toplamaz."]),
    ("Değişiklikler", ["Bu politika değişirse güncel metin uygulamada ve bu sayfada yayımlanır; tarih yenilenir."]),
    ("İletişim", [f"Sorular ve hata bildirimleri için: {POSTA}"]),
]

# ---------------- Kullanım şartları (TR) ----------------
SARTLAR_TR = [
    ("Uygulama", ["Kutsal Işık; Kur'an-ı Kerîm, Tevrat ve İncil metinlerini ve çevirilerini kaynağıyla birlikte, internetsiz okumak için sunar. Okuma her zaman ücretsiz ve reklamsızdır. Uygulamayı kullanarak bu şartları kabul etmiş olursun."]),
    ("Metinler ve lisanslar", ["Kutsal metinler ve çeviriler kendi lisanslarıyla, değiştirilmeden kullanılır. Her metnin kaynağı ve lisansı uygulamadaki \"Kaynaklar ve lisanslar\" sayfasında yazar. Bu metinlerin hakları sahiplerine aittir."]),
    ("Kutsal Işık Artı", [[
        "Artı; tüm ortam sesleri ve müziği, ışıklı ana ekran ve kilit ekranı araçlarını (widget), tüm kâğıt ve temaları açar. Kutsal kitaplar, mealler, arama, yer imleri ve içerik bölümleri satın alma gerektirmez.",
        "Seçenekler: aylık abonelik, yıllık abonelik ve tek seferlik ömür boyu satın alma. Güncel fiyat satın almadan önce uygulamada mağazadan okunarak gösterilir.",
        "Aylık ve yıllık aboneliklerde yeni abonelere 1 haftalık ücretsiz deneme sunulabilir. Deneme bitmeden iptal edersen ücret alınmaz. Deneme hakkı abonelik grubu başına bir kezdir.",
        "Ödeme, satın almayı onayladığında Apple Kimliği (ya da Google Play) hesabından alınır.",
        "Abonelik, dönem bitiminden en az 24 saat önce iptal edilmezse aynı süre ve fiyatla kendiliğinden yenilenir; yenileme ücreti dönem bitiminden önceki 24 saat içinde alınır.",
        "Aboneliği iOS'ta Ayarlar > Apple Kimliği > Abonelikler bölümünden yönetebilir ve iptal edebilirsin. İptal, mevcut dönemin sonunda geçerli olur.",
        "Ömür boyu satın alma bir kez ödenir, yenilenmez.",
        "İadeler Apple'ın (ya da Google'ın) kurallarına göre, onların üzerinden yapılır.",
        "Satın alımlarını başka bir cihazda \"Satın alımları geri yükle\" ile geri yükleyebilirsin.",
    ]]),
    ("Sorumluluk", ["Uygulama olduğu gibi sunulur. Metinlerin doğru aktarılması için özen gösteririz. Uygulama dinî yorum ya da fetva vermez."]),
    ("Apple kullanıcıları", [f'iOS\'ta Apple\'ın standart son kullanıcı lisans sözleşmesi (EULA) de geçerlidir: <a href="{EULA}">{EULA}</a>']),
    ("Değişiklikler ve iletişim", ["Şartlar değişirse güncel metin uygulamada ve bu sayfada yayımlanır. Sorular için: " + POSTA]),
]

PRIVACY_EN = [
    ("Data we collect", ["We collect no personal data. The app has no accounts, sign-up, ads, analytics or tracking. We run no servers; the app sends us nothing."]),
    ("Information stored on your device", ["The following stays on your device only and never reaches us:", [
        "Your reading preferences (translation, text size, language, religion), bookmarks and notes.",
        "The verses for the coming days shown by home screen and lock screen widgets, plus a short summary of your purchase status (so widgets work while the app is closed).",
        "Your notification and reminder times.",
    ], "Deleting the app deletes this information. A wallpaper is saved to your photo library only when you ask; the app does not read your photos."]),
    ("Purchases", ["Kutsal Işık Plus (monthly or yearly subscription, or a one-time lifetime purchase) is bought through the Apple App Store or Google Play. We never see or store your payment details. Purchase status is checked on your device with the store. Information Apple and Google process is covered by their own privacy policies."]),
    ("Notifications", ["Daily verse and special-day reminders are optional and scheduled entirely on your device. You can turn them off at any time in your phone settings."]),
    ("Children", ["The app collects no personal data from anyone, including children."]),
    ("Changes", ["If this policy changes, the updated text is published in the app and on this page with a new date."]),
    ("Contact", [f"For questions or bug reports: {POSTA}"]),
]

TERMS_EN = [
    ("The app", ["Kutsal Işık presents the Quran, Torah and Gospel texts and their translations, with sources, for offline reading. Reading is always free and ad-free. By using the app you accept these terms."]),
    ("Texts and licences", ["Scriptures and translations are used unchanged under their own licences. The source and licence of each text is listed on the in-app \"Sources and licences\" page. Rights to these texts belong to their owners."]),
    ("Kutsal Işık Plus", [[
        "Plus unlocks all ambient sounds and music, illuminated home screen and lock screen widgets, and all papers and themes. Scriptures, translations, search, bookmarks and content sections never require a purchase.",
        "Options: monthly subscription, yearly subscription and a one-time lifetime purchase. The current price is read from the store and shown in the app before you buy.",
        "New subscribers to the monthly or yearly plan may get a 1-week free trial. Cancel before the trial ends and you will not be charged. The trial is available once per subscription group.",
        "Payment is charged to your Apple ID (or Google Play) account at confirmation of purchase.",
        "Subscriptions renew automatically for the same period and price unless cancelled at least 24 hours before the end of the current period; renewal is charged within 24 hours before the period ends.",
        "On iOS, manage or cancel your subscription in Settings > Apple ID > Subscriptions. Cancellation takes effect at the end of the current period.",
        "The lifetime purchase is paid once and does not renew.",
        "Refunds are handled by Apple (or Google) under their rules.",
        "You can restore purchases on another device with \"Restore purchases\".",
    ]]),
    ("Disclaimer", ["The app is provided as is. We take care to present texts accurately. The app does not give religious rulings or interpretations."]),
    ("Apple users", [f'On iOS, Apple\'s standard End User License Agreement (EULA) also applies: <a href="{EULA}">{EULA}</a>']),
    ("Changes and contact", ["If these terms change, the updated text is published in the app and on this page. For questions: " + POSTA]),
]

sayfa("gizlilik.html", "tr", "Gizlilik Politikası",
      f"<h1>Gizlilik Politikası</h1><p class=ust>Son güncelleme: {TARIH_TR}</p><p>Kutsal Işık, kutsal metinleri cihazında, internetsiz okuman için hazırlandı. Seni tanımak, izlemek ya da hakkında bilgi satmak gibi bir amacımız yok.</p>" + bolumler(GIZLILIK_TR))
sayfa("sartlar.html", "tr", "Kullanım Şartları",
      f"<h1>Kullanım Şartları</h1><p class=ust>Son güncelleme: {TARIH_TR}</p>" + bolumler(SARTLAR_TR))
sayfa("privacy.html", "en", "Privacy Policy",
      f"<h1>Privacy Policy</h1><p class=ust>Last updated: {TARIH_EN}</p><p>Kutsal Işık is made for reading scripture offline on your device. We have no interest in identifying you, tracking you or selling information about you.</p>" + bolumler(PRIVACY_EN))
sayfa("terms.html", "en", "Terms of Use",
      f"<h1>Terms of Use</h1><p class=ust>Last updated: {TARIH_EN}</p>" + bolumler(TERMS_EN))
DESTEK_TR = [
    ("İletişim", [f"Soru, öneri ve hata bildirimleri için e-posta: {POSTA}. Genellikle birkaç gün içinde yanıt veririz."]),
    ("Abonelik ve satın almalar", [[
        "Aboneliğini iPhone'da Ayarlar > [adın] > Abonelikler bölümünden görebilir, değiştirebilir ya da iptal edebilirsin.",
        "Satın alımlarını yeni bir cihazda uygulamada Ayarlar > Abonelik > Satın alımları geri yükle ile geri getirebilirsin.",
        "İade talepleri Apple tarafından değerlendirilir: reportaproblem.apple.com",
    ]]),
    ("Widget", ["Ana ekranı basılı tut > Düzenle > Widget Ekle > \"Kutsal Işık\". Kilit ekranı için kilit ekranını basılı tut > Özelleştir > Kilit Ekranı > widget alanı."]),
]
SUPPORT_EN = [
    ("Contact", [f"For questions, suggestions and bug reports, email: {POSTA}. We usually reply within a few days."]),
    ("Subscriptions and purchases", [[
        "View, change or cancel your subscription on iPhone in Settings > [your name] > Subscriptions.",
        "Restore purchases on a new device in the app under Settings > Subscription > Restore purchases.",
        "Refund requests are handled by Apple: reportaproblem.apple.com",
    ]]),
    ("Widget", ["Touch and hold the Home Screen > Edit > Add Widget > \"Kutsal Işık\". For the Lock Screen: touch and hold the Lock Screen > Customize > Lock Screen > widget area."]),
]
sayfa("destek.html", "tr", "Destek", "<h1>Destek</h1>" + bolumler(DESTEK_TR))
sayfa("support.html", "en", "Support", "<h1>Support</h1>" + bolumler(SUPPORT_EN))
sayfa("index.html", "tr", "Kutsal Işık",
      "<h1>Kutsal Işık</h1><p>Kur'an-ı Kerîm, Tevrat ve İncil'i internetsiz, kaynağıyla oku. Kilit ekranında günün ayeti.</p>"
      "<ul><li><a href=\"gizlilik.html\">Gizlilik Politikası</a> · <a href=\"privacy.html\">Privacy Policy</a></li>"
      "<li><a href=\"sartlar.html\">Kullanım Şartları</a> · <a href=\"terms.html\">Terms of Use</a></li></ul>"
      "<h2>Destek / Support</h2><p><a href=\"destek.html\">Destek</a> · <a href=\"support.html\">Support</a> · " + POSTA + "</p>"
      "<p>Abonelik: iOS Ayarlar > Apple Kimliği > Abonelikler. Satın alımları uygulamada Ayarlar > Abonelik > Satın alımları geri yükle ile geri yükleyebilirsin.</p>"
      "<p>Subscriptions: iOS Settings > Apple ID > Subscriptions. Restore purchases in the app under Settings > Subscription.</p>")

# Uygulamaya gömülen markdown (docs/gizlilik.md, docs/sartlar.md) için de aynı içerik:
def md(baslik, tarih_satiri, giris, liste, url):
    out = [f"# {baslik}", "", tarih_satiri, "", f"Web: {url}", ""]
    if giris: out += [giris, ""]
    import re
    for h, icerik in liste:
        out += [f"## {h}", ""]
        for p in icerik:
            if isinstance(p, list):
                out += [f"- {re.sub('<[^>]+>', '', x)}" for x in p] + [""]
            else:
                out += [re.sub(r'<a href="([^"]+)">[^<]+</a>', r'\1', p), ""]
    return "\n".join(out)

URL = "https://vergil35.github.io/kutsal-isik-yasal/"
(KOK / "gizlilik.md").write_text(md("Gizlilik Politikası", f"Son güncelleme: {TARIH_TR}", "Kutsal Işık, kutsal metinleri cihazında, internetsiz okuman için hazırlandı. Seni tanımak, izlemek ya da hakkında bilgi satmak gibi bir amacımız yok.", GIZLILIK_TR, URL + "gizlilik.html"), encoding="utf-8")
(KOK / "sartlar.md").write_text(md("Kullanım Şartları", f"Son güncelleme: {TARIH_TR}", "", SARTLAR_TR, URL + "sartlar.html"), encoding="utf-8")
print("tamam")
