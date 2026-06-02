# Reels / Shorts Üretimi (notlar)

Hedef: Veo (bulut) token tüketimini minimuma indir; **yerel üretim varsayılan**, Veo istisna.

## Hat
```
senaryo → görsel/kısa video → MoneyPrinter → ses → altyazı → müzik → final Reels (9:16)
```

## Araçlar
- **MoneyPrinterTurbo** — sahne birleştirme, Ken Burns (yakınlaşma/kaydırma), altyazı + ses + müzik + logo.
- **Edge TTS** — seslendirme · **FFmpeg** — kurgu altyapısı.
- **ComfyUI + AnimateDiff** — yerel "görselden kısa hareket" (atmosfer/açılış sahnesi).
- **Stable Diffusion (Forge / Fooocus)** — yerel AI görsel.
- **Google Veo** — yalnızca tek "dikkat çekici" açılış sahnesi; gerisi yerelde.

## Sahne harcama sırası (her sahne için)
1. Gerçek uygulama ekran kaydı var mı? → kullan.
2. Yerel Forge görseli + MoneyPrinter Ken Burns hareketi yeterli mi?
3. Tek kısa ComfyUI hareketli sahne kaliteyi artırıyor mu?
4. Hâlâ gerekiyorsa **tek** Veo klibi.

## Dersler
- Uygulama arayüzünü diffusion ile ÜRETME; **gerçek ekran kaydı** kullan.
- AnimateDiff gerçekçi sahnede doku bozabilir → stilize/atmosferik sahnelere ayır.
- İlk 1-3 saniyede hook, altyazı büyük, sessiz izleyen de anlasın, sonda tek CTA.
- App Store onayı gelmeden "hemen indir" deme → "çok yakında / incelemede" kullan.
