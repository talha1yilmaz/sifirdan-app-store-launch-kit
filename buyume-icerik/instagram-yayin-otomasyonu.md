# Instagram Yayın Otomasyonu (notlar)

Üretilen Reels/carousel içerikleri **saat sırasına göre otomatik** paylaşmak için.

## Teknoloji
- **Playwright** — kalıcı Chrome profili, web-oturum (sessionid) tabanlı paylaşım.
- **instagrapi** — mobil özel API girişi (Reels/album upload için gerekir; web-oturum
  bağlanmaya yeter ama upload'ta `login_required` verebilir).

## Yapı
- `config/accounts.json` — hesaplar (şifre YAZMA; oturumu tarayıcı girişiyle al).
- `config/settings.json` — yayın saatleri.
- `data/sessions/<hesap>.json` — her hesabın oturumu.
- `data/post_kuyrugu.json` — kuyruk: `hesap, tur(foto|carousel|reel|hikaye), dosyalar, aciklama, hashtag, zaman, durum`.
- `main.py baslat` — zamanı gelen (`zaman <= şimdi`) gönderileri sırayla paylaşır.

## Önemli dersler
- Hiçbir şey kendiliğinden paylaşılmaz; **zamanlayıcı çalışıyor olmalı** (bilgisayar açık).
- Otomatik başlatma: Windows Zamanlanmış Görev / `Registry\...\Run` + gizli `.vbs`.
- Aynı anda iki zamanlayıcıyı engellemek için `scheduler.lock` kullan.
- **Şifreleri düz metin tutma** — ortam değişkeni / gizli dosya kullan.
