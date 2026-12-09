# Boya ERP

Boya fabrikası için ERPNext (Frappe v15) üzerine kurulan özel uygulama.

- **Dil:** Arapça (sağdan sola) ve İngilizce aktif; Türkçe hazır, şimdilik kapalı
- **Mevzuat:** Suriye (vergiler sistem içinden girilir, kod gerekmez)
- **Kalite:** ISO 9001 ve ISO 14001 kayıtları
- **İhracat:** Suudi Arabistan, BAE, Mısır (USD, SAR, AED, EGP)

## İçerik

| Klasör / dosya | Ne işe yarar |
|---|---|
| `boya_erp/` | Frappe uygulaması: özel alanlar, yeni belge türleri, kurulum betikleri |
| `boya_erp/setup/` | İlk kurulum: diller, para birimleri, malzeme grupları, depolar, kazanlar |
| `boya_erp/data_import/` | Excel veri şablonlarını sisteme yükleyen betik |
| `templates/` | Veri toplama Excel şablonu |

## Modüller

ERPNext'in standart modülleri kullanılır; bu uygulama boyaya özel kısımları ekler:

| ERPNext modülü | Bu uygulamanın eklediği |
|---|---|
| Stok | Lot ve son kullanma takibi zorunlu, tehlikeli madde (UN no) alanları |
| Üretim (BOM = formül) | Formül versiyonu, üretim aşaması, kazan kapasitesi |
| Kalite | Boya kalite parametreleri (viskozite, yoğunluk, ΔE, parlaklık…), kalibrasyon kaydı |
| Çevre (ISO 14001) | Atık kaydı |
| İK (HRMS) | Makine yetkinliği, KKD zimmeti |

## Geliştirme ortamı

```bash
bench init --frappe-branch version-15 frappe-bench
cd frappe-bench
bench get-app --branch version-15 erpnext
bench get-app --branch version-15 hrms
bench get-app https://github.com/monaser2087-dotcom/boya-erp
bench new-site boya.local --install-app erpnext --install-app hrms --install-app boya_erp
```
