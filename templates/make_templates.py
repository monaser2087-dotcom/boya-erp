from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

OUT = "boya_erp_veri_sablonlari.xlsx"
F = "Arial"
HDR_FILL = PatternFill("solid", fgColor="1F4E78")
EX_FILL = PatternFill("solid", fgColor="F2F2F2")
IN_FILL = PatternFill("solid", fgColor="FFF2CC")
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
INPUT_ROWS = 300  # rows 5..304 shaded as input area

# Each column: (arabic, english, turkish, width, example, dropdown list or None)
SHEETS = {
    "1-Items": [
        ("رمز المادة", "Item Code", "Malzeme kodu", 14, "PG-001", None),
        ("اسم المادة (عربي)", "Item Name (AR)", "Malzeme adı (AR)", 26, "أكسيد التيتانيوم", None),
        ("اسم المادة (إنكليزي)", "Item Name (EN)", "Malzeme adı (EN)", 26, "Titanium Dioxide", None),
        ("المجموعة", "Item Group", "Grup", 16, "Pigment",
         ["Pigment", "Resin", "Solvent", "Filler", "Additive", "Packaging", "Semi-finished", "Finished"]),
        ("الوحدة", "Unit", "Birim", 10, "kg", ["kg", "L", "pcs", "drum", "pail"]),
        ("الكثافة (غ/مل)", "Density (g/ml)", "Yoğunluk (g/ml)", 14, 4.1, None),
        ("مدة الصلاحية (شهر)", "Shelf Life (months)", "Raf ömrü (ay)", 16, 24, None),
        ("مادة خطرة؟", "Hazardous?", "Tehlikeli mi?", 12, "No", ["Yes", "No"]),
        ("رقم UN", "UN Number", "UN no", 10, "", None),
        ("الحد الأدنى للمخزون", "Min Stock", "Min. stok", 14, 500, None),
        ("المستودع الافتراضي", "Default Warehouse", "Varsayılan depo", 18, "Warehouse 1", None),
    ],
    "2-Formulas": [
        ("رمز المنتج", "Product Code", "Ürün kodu", 14, "SB-100", None),
        ("اسم المنتج", "Product Name", "Ürün adı", 24, "Base Paint White", None),
        ("إصدار التركيبة", "Formula Version", "Formül versiyonu", 14, "v1", None),
        ("كمية الدفعة الأساسية (كغ)", "Batch Basis (kg)", "Parti bazı (kg)", 16, 100, None),
        ("رمز المكوّن", "Component Code", "Bileşen kodu", 14, "PG-001", None),
        ("الكمية (كغ)", "Quantity (kg)", "Miktar (kg)", 12, 22.5, None),
        ("المرحلة", "Stage", "Aşama", 16, "Grinding",
         ["Premix", "Grinding", "Let-down", "Tinting", "Filling"]),
        ("ملاحظات", "Notes", "Not", 30, "", None),
    ],
    "3-Customers": [
        ("رمز العميل", "Customer Code", "Müşteri kodu", 14, "C-001", None),
        ("اسم العميل (عربي)", "Customer Name (AR)", "Müşteri adı (AR)", 26, "شركة الأمل للتجارة", None),
        ("اسم العميل (إنكليزي)", "Customer Name (EN)", "Müşteri adı (EN)", 26, "Al Amal Trading", None),
        ("النوع", "Type", "Tip", 14, "Export",
         ["Dealer", "Project", "Industrial", "Export", "Retail"]),
        ("البلد", "Country", "Ülke", 16, "United Arab Emirates",
         ["Syria", "Saudi Arabia", "United Arab Emirates", "Egypt", "Other"]),
        ("المدينة", "City", "Şehir", 14, "Dubai", None),
        ("الهاتف", "Phone", "Telefon", 16, "+971 4 000 0000", None),
        ("البريد الإلكتروني", "Email", "E-posta", 24, "info@example.com", None),
        ("الرقم الضريبي", "Tax ID", "Vergi no", 16, "", None),
        ("العملة", "Currency", "Para birimi", 10, "AED", ["SYP", "USD", "SAR", "AED", "EGP"]),
        ("حد الائتمان", "Credit Limit", "Kredi limiti", 14, 20000, None),
        ("مدة السداد (يوم)", "Payment Terms (days)", "Vade (gün)", 14, 60, None),
        ("لغة المستندات", "Document Language", "Belge dili", 14, "Arabic", ["Arabic", "English"]),
    ],
    "4-Suppliers": [
        ("رمز المورد", "Supplier Code", "Tedarikçi kodu", 14, "S-001", None),
        ("اسم المورد", "Supplier Name", "Tedarikçi adı", 28, "Example Chemicals Co.", None),
        ("البلد", "Country", "Ülke", 16, "Syria", None),
        ("المدينة", "City", "Şehir", 14, "Damascus", None),
        ("الهاتف", "Phone", "Telefon", 16, "", None),
        ("البريد الإلكتروني", "Email", "E-posta", 24, "", None),
        ("الرقم الضريبي", "Tax ID", "Vergi no", 16, "", None),
        ("العملة", "Currency", "Para birimi", 10, "USD", ["SYP", "USD", "SAR", "AED", "EGP", "EUR"]),
        ("المواد المورّدة", "Items Supplied", "Sağladığı malzemeler", 30, "PG-001, RS-002", None),
        ("مدة السداد (يوم)", "Payment Terms (days)", "Vade (gün)", 14, 30, None),
    ],
    "5-Opening Stock": [
        ("رمز المادة", "Item Code", "Malzeme kodu", 14, "PG-001", None),
        ("المستودع", "Warehouse", "Depo", 16, "Warehouse 1", None),
        ("رقم الدفعة (اللوت)", "Batch / Lot No", "Lot no", 16, "L2026-0001", None),
        ("الكمية", "Quantity", "Miktar", 12, 850, None),
        ("الوحدة", "Unit", "Birim", 10, "kg", ["kg", "L", "pcs", "drum", "pail"]),
        ("تكلفة الوحدة", "Unit Cost", "Birim maliyet", 14, 2.35, None),
        ("العملة", "Currency", "Para birimi", 10, "USD", ["SYP", "USD"]),
        ("تاريخ الإنتاج", "Manufacture Date", "Üretim tarihi", 16, "2026-10-15", None),
        ("تاريخ انتهاء الصلاحية", "Expiry Date", "Son kullanma", 16, "2028-10-15", None),
    ],
    "6-Employees": [
        ("الرقم الوظيفي", "Employee ID", "Sicil no", 12, "E-001", None),
        ("الاسم الكامل (عربي)", "Full Name (AR)", "Ad soyad (AR)", 24, "أحمد محمد", None),
        ("الاسم الكامل (إنكليزي)", "Full Name (EN)", "Ad soyad (EN)", 24, "Ahmad Mohammad", None),
        ("القسم", "Department", "Departman", 16, "Production",
         ["Management", "Production", "Warehouse", "Quality", "Lab / R&D", "Sales", "Accounting", "HR"]),
        ("المسمى الوظيفي", "Position", "Pozisyon", 18, "Operator", None),
        ("تاريخ التعيين", "Date of Joining", "İşe giriş", 14, "2024-03-01", None),
        ("تاريخ الميلاد", "Date of Birth", "Doğum tarihi", 14, "1990-05-20", None),
        ("الهاتف", "Phone", "Telefon", 16, "", None),
        ("الوردية", "Shift", "Vardiya", 12, "Morning", ["Morning", "Evening", "Night"]),
        ("الآلات المؤهل عليها", "Qualified Machines", "Yetkin olduğu makineler", 24, "Tank 1, Tank 2", None),
    ],
    "7-Quality Specs": [
        ("رمز المنتج", "Product Code", "Ürün kodu", 14, "SB-100", None),
        ("نقطة الفحص", "Inspection Point", "Kontrol noktası", 16, "Final",
         ["Incoming", "In-process", "Final", "Pre-shipment"]),
        ("المعيار", "Parameter", "Parametre", 20, "Viscosity", None),
        ("الوحدة", "Unit", "Birim", 10, "KU", None),
        ("الحد الأدنى", "Min", "Min", 10, 95, None),
        ("الحد الأعلى", "Max", "Max", 10, 105, None),
        ("القيمة المستهدفة", "Target", "Hedef", 10, 100, None),
        ("طريقة الاختبار", "Test Method", "Test yöntemi", 20, "Stormer viscometer", None),
    ],
    "8-Warehouses & Tanks": [
        ("النوع", "Type", "Tip", 14, "Tank", ["Warehouse", "Tank"]),
        ("الاسم", "Name", "Ad", 20, "Tank 1", None),
        ("السعة", "Capacity", "Kapasite", 12, 2000, None),
        ("وحدة السعة", "Capacity Unit", "Kapasite birimi", 14, "kg", ["kg", "L", "m2"]),
        ("الموقع", "Location", "Konum", 20, "Production hall", None),
        ("ملاحظات", "Notes", "Not", 30, "", None),
    ],
}

wb = Workbook()
guide = wb.active
guide.title = "0-Guide"
guide.sheet_view.showGridLines = False
lines = [
    ("Paint Factory ERP – Data Collection Templates", True, 14),
    ("قوالب جمع البيانات – نظام ERP لمصنع الدهانات", True, 14),
    ("Boya Fabrikası ERP – Veri toplama şablonları", True, 14),
    ("", False, 11),
    ("How to fill / طريقة التعبئة / Nasıl doldurulur", True, 12),
    ("1. Rows 1–3 are headers (Arabic / English / Turkish). Do not change them.", False, 11),
    ("   الصفوف 1–3 عناوين (عربي / إنكليزي / تركي). لا تغيّرها.", False, 11),
    ("   1–3. satırlar başlık (Arapça / İngilizce / Türkçe). Değiştirmeyin.", False, 11),
    ("2. Row 4 (grey, italic) is an EXAMPLE. Delete or overwrite it.", False, 11),
    ("   الصف 4 (رمادي) مثال فقط. احذفه أو اكتب فوقه.", False, 11),
    ("   4. satır (gri) örnektir. Silin veya üzerine yazın.", False, 11),
    ("3. Enter your data from row 5 in the yellow area. Cells with a list: pick from the dropdown.", False, 11),
    ("   أدخل البيانات من الصف 5 في المنطقة الصفراء. الخلايا ذات القائمة: اختر من القائمة.", False, 11),
    ("   Verileri 5. satırdan itibaren sarı alana girin. Listeli hücrelerde listeden seçin.", False, 11),
    ("4. Dates as YYYY-MM-DD (e.g. 2026-12-31). Codes must be unique.", False, 11),
    ("   التواريخ بصيغة YYYY-MM-DD. الرموز يجب ألا تتكرر.", False, 11),
    ("   Tarihler YYYY-AA-GG biçiminde. Kodlar tekrar etmemeli.", False, 11),
    ("5. Codes in Formulas / Opening Stock must exist in 1-Items.", False, 11),
    ("   الرموز في التركيبات والمخزون الافتتاحي يجب أن تكون موجودة في 1-Items.", False, 11),
    ("   Formül ve açılış stokundaki kodlar 1-Items sayfasında olmalı.", False, 11),
    ("", False, 11),
    ("Sheets / الأوراق / Sayfalar", True, 12),
    ("1-Items: raw materials, packaging, semi-finished, finished products", False, 11),
    ("2-Formulas: one row per component of each product formula", False, 11),
    ("3-Customers, 4-Suppliers: contact and payment terms", False, 11),
    ("5-Opening Stock: current stock per warehouse and lot", False, 11),
    ("6-Employees: staff list (salaries are NOT collected here)", False, 11),
    ("7-Quality Specs: quality card limits per product and inspection point", False, 11),
    ("8-Warehouses & Tanks: the 2 warehouses and 2 tanks, add more if needed", False, 11),
    ("", False, 11),
    ("Tax rates are not collected: they will be entered later inside the system.", False, 11),
    ("نسب الضرائب لا تُجمع هنا: ستُدخل لاحقاً داخل النظام.", False, 11),
    ("Vergi oranları burada toplanmaz: sonra sistem içinden girilecek.", False, 11),
]
for i, (txt, bold, size) in enumerate(lines, start=1):
    c = guide.cell(row=i, column=1, value=txt)
    c.font = Font(name=F, bold=bold, size=size)
guide.column_dimensions["A"].width = 110

for name, cols in SHEETS.items():
    ws = wb.create_sheet(name)
    ws.freeze_panes = "A5"
    for j, (ar, en, tr, width, ex, opts) in enumerate(cols, start=1):
        col = get_column_letter(j)
        ws.column_dimensions[col].width = max(width, 14)
        for r, (val, font) in enumerate([
            (ar, Font(name=F, bold=True, color="FFFFFF", size=11)),
            (en, Font(name=F, bold=True, color="FFFFFF", size=10)),
            (tr, Font(name=F, italic=True, color="D9E1F2", size=9)),
        ], start=1):
            c = ws.cell(row=r, column=j, value=val)
            c.font = font
            c.fill = HDR_FILL
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = BORDER
        ex_cell = ws.cell(row=4, column=j, value=ex if ex != "" else None)
        ex_cell.font = Font(name=F, italic=True, color="808080")
        ex_cell.fill = EX_FILL
        ex_cell.border = BORDER
        for r in range(5, 5 + INPUT_ROWS):
            c = ws.cell(row=r, column=j)
            c.fill = IN_FILL
            c.border = BORDER
            c.font = Font(name=F)
        if opts:
            dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
            dv.error = "Choose from the list / اختر من القائمة"
            dv.showErrorMessage = True
            ws.add_data_validation(dv)
            dv.add(f"{col}4:{col}{4 + INPUT_ROWS}")
    ws.row_dimensions[1].height = 30
    ws.row_dimensions[2].height = 18
    ws.cell(row=4, column=len(cols) + 1, value="← example / مثال / örnek").font = Font(
        name=F, italic=True, color="808080", size=9)

wb.save(OUT)
print("saved", OUT)
