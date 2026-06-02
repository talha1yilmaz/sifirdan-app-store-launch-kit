# app.json — Önemli Alanlar (iOS App Store)

Kritik ayarlar (eksik olursa red veya çökme):

| Alan | Örnek | Neden önemli |
|---|---|---|
| `ios.bundleIdentifier` | `com.yourapp.app` | App Store kimliği. eas submit + Apple ile aynı olmalı. |
| `ios.buildNumber` | `"1"` | `appVersionSource: remote` ise EAS otomatik artırır. |
| `ios.supportsTablet` | `false` | iPad desteklemiyorsan false (yine de Apple iPad'de test edebilir). |
| `ios.usesAppleSignIn` | `true` | "Sign in with Apple" varsa zorunlu. |
| `ios.infoPlist.ITSAppUsesNonExemptEncryption` | `false` | Yoksa her build'de şifreleme sorusu çıkar. |
| `ios.infoPlist.NS*UsageDescription` | açıklama metni | Kamera/galeri/konum izni Türkçe açıklama ister. |
| `extra.supabaseUrl` / `extra.supabaseAnonKey` | public değerler | Crash fallback (bkz red-cozumleri.md Red 1). |
| `plugins` | expo-router, expo-secure-store, expo-apple-authentication... | Kullandığın her native modülü ekle. |

> **Kullanılmayan izin ekleme.** Kodda kullanmadığın bir izni (ör. arka plan konumu)
> bildirmek Apple reddine yol açar.

> **İkon opak olmalı** (alfa/şeffaflık yok). Şeffaf ikon otomatik reddedilir.
