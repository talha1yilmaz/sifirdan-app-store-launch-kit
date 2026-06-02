# AI Görsel Üretimi (notlar)

Yerelde (bilgisayarda, ücretsiz) marka görselleri + Reels sahneleri üretmek için.

## Kurulum
- **StabilityMatrix** ile kolay kurulum (ComfyUI + Forge'u yönetir).
- Donanım: NVIDIA GPU önerilir (biz RTX 4070 SUPER 12 GB kullandık).

## Motorlar & modeller
- **Forge** (Stable Diffusion WebUI) — fotogerçekçi görsel. Model: `RealVisXL V4.0`.
- **ComfyUI** — düğüm tabanlı, video için AnimateDiff. Modeller: `DreamShaper_8`, `ToonYou_beta6`.
- **Fooocus** — basit arayüz, hızlı görsel.

## Bellek kuralı (sınırlı RAM)
- Görsel üretirken **Forge açık, ComfyUI kapalı**.
- Hareketli sahne üretirken **ComfyUI açık, Forge kapalı**.

## MoneyPrinter ile bağ
- MoneyPrinter içine `local_forge` görsel sağlayıcısı eklenebilir (varsayılan).
- Bulut yedekler: Pollinations · Hugging Face · DALL-E.
- Her marka için sabit stil ayarı kullan (renk/ton tutarlılığı).
