# 🚀 Sıfırdan App Store'a — Launch Kit Yol Haritası

> **Amaç:** EmlakPilot'u App Store'a çıkarırken kullandığımız her şeyi (script, şablon,
> servis, araç, ders) damıtıp **herkesin kullanabileceği public bir GitHub kiti** yapmak.
> Kendi diğer uygulamalarımızda da kullanacağız: **yoldaş** ve **alocukurhattı**.
>
> **Tetik:** Bu kit, EmlakPilot **App Store incelemesinden geçtikten sonra** yayınlanacak.
> **Kapsam:** Sadece kit (uygulama kaynak kodu yok). **Görünürlük:** Public.

---

## 🧰 KULLANDIĞIMIZ HER ŞEY (Künye / "Bunları da kullandık")

### Uygulama çatısı
- **Expo** SDK 54 · **React Native** 0.81 · **React** 19 · **expo-router** 6 (dosya tabanlı yönlendirme)
- **TypeScript** 5.9

### Expo modülleri
expo-apple-authentication · expo-constants · expo-device · expo-file-system · expo-font ·
expo-image-picker · expo-linking · expo-media-library · expo-notifications · expo-secure-store ·
expo-sharing · expo-splash-screen · expo-status-bar · expo-updates

### UI / yardımcı kütüphaneler
react-native-safe-area-context · react-native-screens · react-native-view-shot (paylaşım kartı) ·
react-native-url-polyfill · @expo-google-fonts/plus-jakarta-sans · @react-native-async-storage/async-storage

### Backend & servisler
- **Supabase** — PostgreSQL · Auth (GoTrue) · Storage · Edge Functions (Deno) · Row-Level Security
- **@supabase/supabase-js**
- **DeepSeek API** — AI ilan açıklaması + AI arama (Supabase edge function üzerinden çağrılır)
- **Sentry** (@sentry/react-native) — çökme & performans izleme
- **Resend** — kayıt doğrulama e-postası (SMTP) için planlandı

### Build / dağıtım
- **EAS Build** + **EAS Submit** (Expo Application Services)
- **App Store Connect** + **Apple Developer**
- **GitHub Pages** — yasal sayfalar (privacy/terms/support) hosting

### Görsel & tasarım
- **Python Pillow (PIL)** + **numpy** — App Store ekran görüntüsü üreteci (çerçeve + renk + highlight + glow)
- Fontlar: **Plus Jakarta Sans** · **Clash Display** · **PP Editorial New** (tasarım) · **Segoe UI** (script)
- Stil: **Soft Structuralism** · mockup üretimi: **Gemini** · referans: **taste-skill**

### 📣 Sosyal medya & içerik üretimi (uygulamayı büyütme tarafı)
> App Store'a çıkarmak kadar, çıkardıktan sonra büyütmek de yolculuğun parçası.
> Aynı içerik hattını 3 uygulama paylaşıyor: **EmlakPilot · Yoldaş · Alo Çukur Hattı**.

**Otomatik yayınlama (Instagram)**
- **Playwright** — kalıcı Chrome profili, web-oturum (sessionid) tabanlı paylaşım
- **instagrapi** — mobil özel API girişi (Reels / carousel upload)
- Python kuyruk sistemi — `post_kuyrugu.json` + saat sırasına göre otomatik yayın (`main.py baslat`)
- Windows Zamanlanmış Görev / VBS / Registry Run — bilgisayar açılışında otomatik başlatma

**AI video üretimi (Reels/Shorts — yerel öncelikli, Veo token tasarrufu)**
- **MoneyPrinterTurbo** — sahne birleştirme, Ken Burns zoom/pan, altyazı + ses + müzik + logo
- **Edge TTS** — seslendirme · **FFmpeg** — video kurgu altyapısı
- **ComfyUI** (+ AnimateDiff-Evolved, VideoHelperSuite) — yerel image-to-video
- **Stable Diffusion WebUI Forge** · **Fooocus** — yerel AI görsel (model: `RealVisXL V4.0`)
- **ComfyUI SD modelleri:** `DreamShaper_8`, `ToonYou_beta6` · hareket: `AnimateDiff v3_sd15_mm`
- **Wan / LTX** image-to-video (taslak/deneme) · **Google Veo** — yalnızca tek "kurtarma" sahnesi
- Bulut görsel sağlayıcılar (MoneyPrinter): **Pollinations · Hugging Face · DALL-E** (yedek; varsayılan `local_forge`)
- Ek motorlar: `deepseek/deep-printfilm` (sahne tabanlı Reels) · `AI_Tools_New` (Gayrimenkul Reels Suite)
- Donanım: yerel **NVIDIA RTX 4070 SUPER (12 GB VRAM)** — hibrit hat `build_hybrid_reels.py` + `local_comfy_render.py`

**Görsel & carousel**
- **PIL/Pillow** carousel üreteci (`create_*_carousel.py`) — Instagram 1080×1080 bilgi carousel'leri (Playwright ile HTML→PNG)
- **Pexels** / **loremflickr** — stok fotoğraf
- **virtual-staging** (AI sanal dekorasyon) — araç havuzu

**İçerik üretim skill'leri (Claude / Codex)**
- `brand-guidelines` · `canvas-design` · `high-end-visual-design` · `imagegen` / `generate-image` ·
  `video-frames` · `writing` · `shipping-and-launch` · `design-taste-frontend` · `redesign-existing-projects`
- Kaynak: anthropics-skills · ScienceClaw/skills · agent-skills

**Diğer otomasyonlar**
- **WhatsApp otomasyonu** (paylaşım / lead) · **Data-scrapper / Scrapling** (veri toplama) · **youtube-agent** (YouTube içerik)

### Test & DB araçları
Jest + jest-expo · pg (Postgres bağlantısı) · dotenv · turkey-city-regions (il/ilçe verisi)

### İletişim / otomasyon
- **Telegram bot** (bildirim) · **WhatsApp** (wa.me deep link)

### Geliştirme asistanları
- **Claude Code** (Opus 4.8) · **Codex**
- Claude skill'leri: `predeploy-audit` · `karpathy-guidelines` · `verification-before-completion` ·
  `test-driven-development` · `systematic-debugging` · `writing-plans`

### Referans / ilham (kullanmadık ama baktık)
- **YUZU-Hub/appscreen** — App Store screenshot aracı (3D mockup fikri buradan)
- **planports.com** — rakip emlak CRM (özellik referansı)
- ~~1dhswd/realestate-crm~~ — değerlendirildi, yığınımıza (.NET) uymadı → elendi

---

## 📦 KİT REPO YAPISI

```
appstore-launch-kit/
├─ README.md                         # Sıfırdan mağazaya: tam akış rehberi
├─ screenshots/
│   ├─ make_framed_screenshots.py    # v2 çerçeveli görsel üreteci (PIL)
│   └─ ornek-onceki-sonraki/
├─ store-assets/
│   ├─ privacy-policy.html  terms.html  support.html   # marka placeholder'lı şablon
│   └─ metadata-template.md          # açıklama + reviewer notes + age rating
├─ eas/
│   ├─ eas.json.example              # build/submit profilleri + env bloğu
│   └─ app.json.notes.md             # bundle id, izinler, Apple Sign-in, encryption flag
├─ backend-supabase/
│   ├─ edge-functions/               # örnek iskelet (placeholder)
│   ├─ rls-migration-ornek.sql
│   └─ seed-scripts/
├─ checklists/
│   └─ predeploy-audit.md            # deploy öncesi denetim listesi
├─ buyume-icerik/                    # 📣 uygulamayı büyütme: sosyal medya & içerik
│   ├─ carousel-uretici/             # Instagram carousel scriptleri (PIL + Playwright)
│   ├─ instagram-yayin-otomasyonu.md # Playwright + instagrapi kuyruk/zamanlayıcı akışı
│   ├─ reels-shorts-notlari.md       # MoneyPrinterTurbo + ComfyUI/AnimateDiff + Forge + Veo
│   └─ ai-gorsel-notlari.md          # Stable Diffusion (Forge/Fooocus) kullanımı
└─ red-cozumleri.md                  # ⭐ gerçek Apple red'leri + çözümleri
```

⭐ **`red-cozumleri.md` en değerli dosya** — bizzat yaşadığımız 3 Apple reddi:
1. **2.1a açılışta crash** → EAS production'da `.env` yüklenmiyor, top-level `createClient` çöküyor → `app.json extra` fallback.
2. **2.1 expired-subscription** → deneme bitince kilit + IAP yok → reviewer takılıyor.
3. **3.1.1 metadata** → B2B/IAP-yok ama açıklamada abonelik reklamı → çelişki.

---

## 🗺️ BAŞTAN SONA YOL HARİTASI

### Faz 0 — Uygulama (✅ TAMAMLANDI)
Backend + CRM + tasarım + App Store hazırlık + build 10 gönderildi. (EmlakPilot)

### Faz 1 — Kit reposunu kur ⏳ (tetik: EmlakPilot onaylanınca)
- [ ] GitHub'da public `appstore-launch-kit` reposu aç
- [ ] Klasör iskeletini oluştur (yukarıdaki yapı)

### Faz 2 — İçeriği doldur
- [ ] `screenshots/make_framed_screenshots.py` kopyala + örnek görseller
- [ ] `store-assets/` HTML + metadata şablonlarını markadan arındır (placeholder)
- [ ] `eas/` örnek config + notlar
- [ ] `backend-supabase/` örnek edge function + RLS + seed iskeleti
- [ ] `checklists/predeploy-audit.md`
- [ ] `buyume-icerik/` — carousel scriptleri + Reels/Shorts (MoneyPrinterTurbo/FFmpeg) + AI görsel (Stable Diffusion) notları
- [ ] `red-cozumleri.md` (3 red + çözüm, detaylı)

### Faz 3 — Güvenlik temizliği
- [ ] Tüm gerçek sırları `your-...` placeholder yap (Supabase key, şifre, sertifika, DSN)
- [ ] `git secret` taraması (sızıntı yok teyidi)
- [ ] Üçüncü-parti klon yok (Fooocus/Scrapling vb. dahil edilmez)

### Faz 4 — Yayınla
- [ ] README'yi tamamla (künye + adım adım rehber + ekran görüntüleri)
- [ ] LICENSE (MIT) ekle
- [ ] Public push → repoyu duyur

### Faz 5 — Tekrar kullan
- [ ] **yoldaş** uygulamasında kiti kullan
- [ ] **alocukurhattı** uygulamasında kiti kullan

---

## 🔒 KURALLAR
- **Sır asla girmez:** gerçek anahtar/şifre/sertifika yok; hepsi placeholder.
- **Üçüncü-parti repolar yayınlanmaz** (bizim değil).
- **Tetik kesin:** EmlakPilot geçmeden kit push edilmez.
