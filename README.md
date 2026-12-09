# Boya ERP

Boya fabrikası için ERPNext üzerine kurulan özel uygulama. Frappe/ERPNext sürüm 15 ve 16 ile test edildi (Frappe Cloud sitesi sürüm 16).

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
| Stok | Yoğunluk, tehlikeli madde, UN no, ADR sınıfı, SDS eki |
| Üretim (BOM = formül) | Formül versiyonu ve onayı (onaysız formülle iş emri açılmaz), üretim aşaması, kazan kapasitesi |
| Kalite | Boya kalite parametreleri (viskozite, yoğunluk, ΔE, parlaklık…), kalibrasyon kaydı |
| Çevre (ISO 14001) | Atık kaydı |
| İK (HRMS) | Makine yetkinliği |

## Geliştirme ortamı

```bash
bench init --frappe-branch version-16 frappe-bench
cd frappe-bench
bench get-app --branch version-16 https://github.com/frappe/erpnext
bench get-app --branch version-16 https://github.com/frappe/hrms
bench get-app https://github.com/monaser2087-dotcom/boya-erp --branch claude/boya-erp-initial
bench new-site boya.local --install-app erpnext --install-app hrms --install-app boya_erp
```
