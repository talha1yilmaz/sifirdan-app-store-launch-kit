# ⭐ Apple Red Çözümleri — Bizzat Yaşadıklarımız

> En değerli dosya. App Store incelemesinde **gerçekten aldığımız red'ler** ve
> bunları nasıl çözdüğümüz. Bu hatalar internette zor bulunur; sen aynı tuzaklara düşme.

---

## 🔴 Red 1 — Guideline 2.1a: Açılışta çökme (crash on launch)

**Apple ne dedi:** Uygulama açılışta çöküyor (iPad'de test edildi).

**Gerçek sebep:** `supabase.ts` modülü yüklenirken üst seviyede
`createClient(process.env.EXPO_PUBLIC_SUPABASE_URL, ...)` çağırıyordu. Bu env
değişkenleri `.env` dosyasından geliyordu ama:
- `.env` dosyası `.gitignore`'daydı,
- **EAS bulut build'i `.env`'i yüklemiyor**,
- sonuç: değerler `undefined` → `createClient(undefined, ...)` → **açılışta throw → crash**.

> Expo Go'da çalışmasının sebebi: `npx expo start` `.env`'i yerelde okur.
> Production build okumaz. Bu yüzden "bende çalışıyordu" tuzağı.

**Çözüm (3 katman):**
1. `eas.json` → `build.production.env` bloğuna `EXPO_PUBLIC_*` değerlerini yaz.
2. `app.json` → `extra` içine de public değerleri (fallback) koy.
3. `supabase.ts` → env yoksa `Constants.expoConfig.extra`'dan oku, **yoksa çökme**:
   ```ts
   const url = process.env.EXPO_PUBLIC_SUPABASE_URL ?? extra.supabaseUrl ?? '';
   ```

**Kural:** `EXPO_PUBLIC_*` env'ler EAS production build'de **mutlaka** `eas.json env`'inde
ya da `eas env`'de olmalı — `.env` tek başına yetmez. Üst seviyede init eden kod (createClient,
Sentry vb.) eksik değerde tüm uygulamayı çökertir → ya değeri garanti et ya fallback koy.

---

## 🔴 Red 2 — Guideline 2.1: Süresi dolmuş abonelikli demo hesabı yok

**Apple ne dedi:** "7 günlük deneme bitince uygulamaya erişemiyoruz, satın alma
akışını inceleyemiyoruz. Süresi dolmuş abonelikli bir demo hesabı verin."

**Gerçek sebep:** Deneme süresi dolunca uygulama `trial-expired` ekranında
**kilitleniyordu** ve uygulama-içi satın alma (IAP) olmadığı için reviewer
ilerleyemiyordu → çıkmaz.

**Çözüm (B2B kararı):** Uygulama bir **B2B SaaS** (firmalara satılıyor, kişiye değil).
Apple kuralı: abonelik dışarıda (kurumsal anlaşma) satılıyorsa ve uygulama içinde
IAP/abonelik reklamı yoksa, IAP zorunlu değil. Bu yüzden:
- iOS'ta deneme kilidini **kaldırdık** (`Platform.OS === 'ios'` → kilit yok).
- Trial banner + "Paketler/Abonelik" ekranını iOS'ta **gizledik**.
- Reviewer'a not: "Demo hesabın tam erişimi var, iOS'ta paywall yok."

---

## 🔴 Red 3 — Guideline 3.1.1: Metadata abonelik anlatıyor ama IAP yok

**Apple ne dedi (potansiyel):** App Store açıklaması "7 gün ücretsiz deneme +
299₺/ay paketler" diyor ama uygulamada uygulama-içi satın alma yok → çelişki.

**Gerçek sebep:** Red 2'yi B2B (IAP yok) diye çözdük ama **metadata hâlâ abonelik
reklamı yapıyordu** (açıklama metni, support sayfası, hatta bir ekran görüntüsünde
"Denemenin bitmesine X gün kaldı" banner'ı).

**Çözüm — her yerden abonelik/deneme izini sil:**
- App Store **açıklamasından** fiyat + deneme bloğunu çıkar (B2B ifadeyle değiştir).
- **support.html**'den "ücretsiz deneme" FAQ'sini çıkar.
- **Ekran görüntülerini** banner'sız yeniden çek.
- Reviewer notuna açık yaz: "iOS'ta IAP/abonelik/deneme yok; erişim kurumsal anlaşmayla."

**Kural:** Uygulamanın davranışı ile App Store metadata'sı **birbiriyle tutarlı** olmalı.
Metadata bir şey satıyorsa uygulama onu IAP ile satmalı; satmıyorsa metadata da satmamalı.

---

## 🧪 Bonus — Tüm bunları build'den ÖNCE yakala

`checklists/predeploy-audit.md` listesini her build/submit öncesi çalıştır. Bu 3 red'in
hepsi statik kontrol + canlı testle build almadan yakalanabilirdi (env fallback, demo
hesap canlı girişi, metadata-uygulama tutarlılığı).
