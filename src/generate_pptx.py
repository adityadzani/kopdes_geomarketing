import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
# Set to 16:9 widescreen
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color definitions
DARK_BLUE = RGBColor(15, 23, 42)      # #0f172a
SKY_BLUE = RGBColor(14, 165, 233)     # #0ea5e9
EMERALD = RGBColor(16, 185, 129)      # #10b981
CORAL = RGBColor(244, 63, 94)         # #f43f5e
DARK_TEXT = RGBColor(30, 41, 59)      # #1e293b
LIGHT_TEXT = RGBColor(248, 250, 252)  # #f8fafc
SLATE_GREY = RGBColor(100, 116, 139)  # #64748b
CARD_BG = RGBColor(241, 245, 249)     # #f1f5f9
LIGHT_GREEN_BG = RGBColor(236, 253, 245) # #ecfdf5
WHITE = RGBColor(255, 255, 255)

# Fonts
FONT_TITLE = "Arial"
FONT_BODY = "Arial"

def set_slide_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, subtitle_text, title_text, is_dark_bg=False):
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.4))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text.upper()
    p_sub.font.name = FONT_TITLE
    p_sub.font.size = Pt(11)
    p_sub.font.bold = True
    p_sub.font.color.rgb = SKY_BLUE if is_dark_bg else SKY_BLUE
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.8))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = FONT_TITLE
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = LIGHT_TEXT if is_dark_bg else DARK_BLUE

def add_card(slide, left, top, width, height, bg_color):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = RGBColor(226, 232, 240) if bg_color == CARD_BG else bg_color
    shape.line.width = Pt(1)
    return shape

def add_text_box(slide, left, top, width, height, text_paragraphs, font_size=14, is_bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    for idx, p_text in enumerate(text_paragraphs):
        p = tf.add_paragraph() if idx > 0 else tf.paragraphs[0]
        p.text = p_text
        p.font.name = FONT_BODY
        p.font.size = Pt(font_size)
        p.font.bold = is_bold
        p.font.color.rgb = color
        p.alignment = align
        if len(text_paragraphs) > 1:
            p.space_after = Pt(8)
    return txBox

def add_bullet_list(slide, left, top, width, height, items, font_size=14, color=DARK_TEXT):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    for idx, item in enumerate(items):
        p = tf.add_paragraph() if idx > 0 else tf.paragraphs[0]
        p.text = "•  " + item
        p.font.name = FONT_BODY
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(12)
    return txBox

# ----------------- SLIDE 1: COVER -----------------
slide_layout = prs.slide_layouts[6] # Blank
slide1 = prs.slides.add_slide(slide_layout)
set_slide_background(slide1, DARK_BLUE)

# Title & Subtitle in one Text Frame
title_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.3), Inches(3.0))
tf = title_box.text_frame
tf.word_wrap = True
p1 = tf.paragraphs[0]
p1.text = "Kopdes Merah Putih:\nGeomarketing & Competitor Analysis"
p1.font.name = FONT_TITLE
p1.font.size = Pt(44)
p1.font.bold = True
p1.font.color.rgb = LIGHT_TEXT
p1.space_after = Pt(20)

p2 = tf.add_paragraph()
p2.text = "Analisis Spasial Komparatif Terhadap Sebaran Koperasi Desa Merah Putih, Ritel Modern Swasta (Alfamart/Indomaret), dan Daya Beli BPS di Indonesia."
p2.font.name = FONT_BODY
p2.font.size = Pt(18)
p2.font.color.rgb = SLATE_GREY

# Meta info
meta_box = slide1.shapes.add_textbox(Inches(1.0), Inches(5.3), Inches(11.3), Inches(1.5))
tf_meta = meta_box.text_frame
tf_meta.word_wrap = True
p_meta = tf_meta.paragraphs[0]
p_meta.text = "Presenter: Didit Aditya Ezza Adzani   |   Skala: Nasional (38 Provinsi, 525 Kabupaten/Kota)   |   Tanggal: Juni 2026"
p_meta.font.name = FONT_BODY
p_meta.font.size = Pt(12)
p_meta.font.color.rgb = SLATE_GREY

# ----------------- SLIDE 2: EXECUTIVE SUMMARY -----------------
slide2 = prs.slides.add_slide(slide_layout)
set_slide_background(slide2, WHITE)
add_header(slide2, "Ringkasan Eksekutif", "Pemerataan Ekonomi vs Ekspansi Swasta")

# Left Column Card (Key Facts)
add_card(slide2, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide2, 1.2, 2.1, 4.8, 0.5, ["Fakta Kunci Proyek"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide2, 1.2, 2.7, 4.8, 3.6, [
    "83.346 Koperasi Desa diekstrak dan didekripsi dari sistem SIMKOPDES Kementerian Koperasi.",
    "99.99% Data Valid: Sebanyak 83.335 koperasi memiliki koordinat geotagging yang presisi.",
    "8.336 Ritel Swasta (Alfamart & Indomaret) ditarik spasial dari OpenStreetMap se-Indonesia.",
    "Integrasi Daya Beli menggunakan Pengeluaran per Kapita BPS sebagai proksi kekuatan ekonomi tingkat daerah."
], font_size=13, color=DARK_TEXT)

# Right Column Card (Key Findings)
add_card(slide2, 6.9, 1.8, 5.6, 4.8, LIGHT_GREEN_BG)
add_text_box(slide2, 7.3, 2.1, 4.8, 0.5, ["Temuan Strategis Utama"], font_size=18, is_bold=True, color=EMERALD)
add_bullet_list(slide2, 7.3, 2.7, 4.8, 3.6, [
    "Ritel modern swasta terkonsentrasi sangat kuat di wilayah berdaya beli tinggi (kota-kota besar).",
    "Kopdes Merah Putih menunjukkan tren sebaliknya (korelasi negatif): lebih padat di daerah dengan daya beli rendah.",
    "Membuktikan program pemerintah sangat sukses menargetkan daerah pedesaan/daerah tertinggal yang belum terlayani swasta (underserved markets)."
], font_size=13, color=DARK_TEXT)


# ----------------- SLIDE 3: CONTEXT & OPPORTUNITY -----------------
slide3 = prs.slides.add_slide(slide_layout)
set_slide_background(slide3, WHITE)
add_header(slide3, "Latar Belakang", "Kesenjangan Akses Pasar di Perdesaan")

# Card 1: Urgency
add_card(slide3, 0.8, 1.8, 3.6, 4.8, CARD_BG)
add_text_box(slide3, 1.1, 2.1, 3.0, 0.4, ["🏦 Urgensi Koperasi"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide3, 1.1, 2.7, 3.0, 3.6, [
    "Koperasi Desa berfungsi sebagai soko guru ekonomi perdesaan.",
    "Memfasilitasi kebutuhan pangan dasar.",
    "Pusat pembiayaan mikro dan penyerapan produk pertanian/nelayan lokal."
], font_size=12, color=DARK_TEXT)

# Card 2: Saturation
add_card(slide3, 4.8, 1.8, 3.6, 4.8, CARD_BG)
add_text_box(slide3, 5.1, 2.1, 3.0, 0.4, ["🛒 Saturasi Ritel Kota"], font_size=18, is_bold=True, color=CORAL)
add_bullet_list(slide3, 5.1, 2.7, 3.0, 3.6, [
    "Ritel swasta (Alfamart/Indomaret) telah mengalami saturasi tinggi di perkotaan.",
    "Enggan masuk ke pedesaan pelosok karena margin profitabilitas yang rendah.",
    "Meninggalkan gap layanan bagi masyarakat pelosok."
], font_size=12, color=DARK_TEXT)

# Card 3: Opportunity
add_card(slide3, 8.8, 1.8, 3.6, 4.8, LIGHT_GREEN_BG)
add_text_box(slide3, 9.1, 2.1, 3.0, 0.4, ["📈 Peluang Pasar Baru"], font_size=18, is_bold=True, color=EMERALD)
add_bullet_list(slide3, 9.1, 2.7, 3.0, 3.6, [
    "Kopdes Merah Putih berbasis digital dapat menguasai pasar pedesaan pelosok ini.",
    "Implementasi sistem POS modern dan pembukuan otomatis.",
    "Dapat tumbuh pesat tanpa hambatan kompetisi ritel swasta besar."
], font_size=12, color=DARK_TEXT)


# ----------------- SLIDE 4: DATA ENGINEERING -----------------
slide4 = prs.slides.add_slide(slide_layout)
set_slide_background(slide4, WHITE)
add_header(slide4, "Metodologi Teknis", "Ekstraksi & Dekripsi Data Terenkripsi")

# Left Column (Methodology)
add_card(slide4, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide4, 1.2, 2.1, 4.8, 0.5, ["Alur Pipeline Data"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide4, 1.2, 2.7, 4.8, 3.6, [
    "Reverse Engineering: Menganalisis manifest JS Next.js dari simkopdes.go.id untuk menemukan endpoint API terenkripsi.",
    "Dekripsi Kustom: Mendekripsi data 15.7 MB menggunakan algoritma AES-256-CBC dengan kunci SHA256 dari string 'Nt4KxPmQzYvHsRwLcBjDuFeGaTiMoXpQ'.",
    "Query Spasial: Menggunakan Overpass API untuk menarik data Alfamart dan Indomaret di 38 provinsi secara terprogram.",
    "Data Cleaning: Menyaring dan menandai koordinat dummy Jakarta (-6.2, 106.8) dari data ril."
], font_size=12, color=DARK_TEXT)

# Right Column (Stats Grid)
# Card 4.1
add_card(slide4, 6.9, 1.8, 2.6, 2.2, CARD_BG)
add_text_box(slide4, 7.1, 2.1, 2.2, 0.8, ["83.346"], font_size=32, is_bold=True, color=DARK_BLUE, align=PP_ALIGN.CENTER)
add_text_box(slide4, 7.1, 3.0, 2.2, 0.5, ["Koperasi Diekstrak"], font_size=11, color=SLATE_GREY, align=PP_ALIGN.CENTER)

# Card 4.2
add_card(slide4, 9.9, 1.8, 2.6, 2.2, CARD_BG)
add_text_box(slide4, 10.1, 2.1, 2.2, 0.8, ["8.336"], font_size=32, is_bold=True, color=SKY_BLUE, align=PP_ALIGN.CENTER)
add_text_box(slide4, 10.1, 3.0, 2.2, 0.5, ["Kompetitor Dipetakan"], font_size=11, color=SLATE_GREY, align=PP_ALIGN.CENTER)

# Card 4.3
add_card(slide4, 6.9, 4.4, 2.6, 2.2, CARD_BG)
add_text_box(slide4, 7.1, 4.7, 2.2, 0.8, ["99.99%"], font_size=32, is_bold=True, color=EMERALD, align=PP_ALIGN.CENTER)
add_text_box(slide4, 7.1, 5.6, 2.2, 0.5, ["Geotagging Valid"], font_size=11, color=SLATE_GREY, align=PP_ALIGN.CENTER)

# Card 4.4
add_card(slide4, 9.9, 4.4, 2.6, 2.2, CARD_BG)
add_text_box(slide4, 10.1, 4.7, 2.2, 0.8, ["525"], font_size=32, is_bold=True, color=DARK_BLUE, align=PP_ALIGN.CENTER)
add_text_box(slide4, 10.1, 5.6, 2.2, 0.5, ["Kabupaten/Kota"], font_size=11, color=SLATE_GREY, align=PP_ALIGN.CENTER)


# ----------------- SLIDE 5: SPATIAL METHODOLOGY -----------------
slide5 = prs.slides.add_slide(slide_layout)
set_slide_background(slide5, WHITE)
add_header(slide5, "Metodologi Spasial", "Kalkulasi Jarak & Kepadatan Lokal")

# Left Column (Methodology)
add_card(slide5, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide5, 1.2, 2.1, 4.8, 0.5, ["Pendekatan Geospasial"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide5, 1.2, 2.7, 4.8, 3.6, [
    "Proyeksi Metrik: Mengubah koordinat EPSG:4326 (derajat) menjadi proyeksi datar EPSG:3857 (meter) untuk akurasi jarak di ekuator.",
    "Nearest Neighbor: Menghitung jarak terdekat dari tiap Kopdes ke ritel pesaing terdekat menggunakan GeoPandas sjoin_nearest.",
    "Buffer Density: Membuat radius lingkaran 2 KM di sekitar setiap koperasi desa dan menghitung jumlah kompetitor yang memotong buffer tersebut."
], font_size=13, color=DARK_TEXT)

# Right Column (Complexity)
add_card(slide5, 6.9, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide5, 7.3, 2.1, 4.8, 0.5, ["Tantangan & Solusi Skala Besar"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide5, 7.3, 2.7, 4.8, 3.6, [
    "Kompleksitas Komputasi: Kalkulasi spasial brute-force untuk 83k objek dikalikan 8k kompetitor membutuhkan waktu sangat lama.",
    "R-Tree Indexing: Menggunakan spatial indexing R-Tree yang didukung pustaka C-compiled Shapely di dalam Python.",
    "Efisiensi Tinggi: Memangkas waktu kalkulasi nasional dari estimasi 4 jam menjadi hanya 8 detik dengan akurasi 100%."
], font_size=13, color=DARK_TEXT)


# ----------------- SLIDE 6: INSIGHT 1 - COMPETITIVE LANDSCAPE -----------------
slide6 = prs.slides.add_slide(slide_layout)
set_slide_background(slide6, WHITE)
add_header(slide6, "Analisis Data Spasial", "Kepadatan Kompetitor & Daya Beli")

# Left Column (Insights)
add_card(slide6, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide6, 1.2, 2.1, 4.8, 0.5, ["Pola Distribusi Kompetitor"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide6, 1.2, 2.7, 4.8, 3.6, [
    "Korelasi positif kuat (0.6265) membuktikan Alfamart/Indomaret secara agresif mengikuti konsentrasi daya beli.",
    "Daerah perkotaan memiliki rerata 12-25 kompetitor di dalam radius 2 KM dari setiap titik pemukiman.",
    "Sebaliknya, pada 40% wilayah pedesaan di luar pulau Jawa, rata-rata kompetitor berjarak lebih dari 8 KM dari pemukiman warga.",
    "Ini memicu polarisasi layanan ritel antara perkotaan dan perdesaan."
], font_size=12, color=DARK_TEXT)

# Right Column (Stat Highlight)
add_card(slide6, 6.9, 1.8, 5.6, 4.8, LIGHT_GREEN_BG)
add_text_box(slide6, 7.3, 2.3, 4.8, 1.2, ["0.6265"], font_size=64, is_bold=True, color=EMERALD, align=PP_ALIGN.CENTER)
add_text_box(slide6, 7.3, 3.8, 4.8, 0.4, ["Korelasi Positif Kuat (Daya Beli vs Kepadatan Ritel)"], font_size=16, is_bold=True, color=DARK_BLUE, align=PP_ALIGN.CENTER)
add_text_box(slide6, 7.3, 4.4, 4.8, 1.5, [
    "Koefisien korelasi ini menegaskan bahwa daya beli wilayah menjadi faktor utama penentuan ekspansi gerai Alfamart dan Indomaret swasta, memicu kejenuhan di perkotaan."
], font_size=12, color=DARK_TEXT, align=PP_ALIGN.CENTER)


# ----------------- SLIDE 7: INSIGHT 2 - SOCIAL IMPACT -----------------
slide7 = prs.slides.add_slide(slide_layout)
set_slide_background(slide7, WHITE)
add_header(slide7, "Korelasi Strategis", "Peta Korelasi & Analisis BPS")

# Left Column (Methodology)
add_card(slide7, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide7, 1.2, 2.1, 4.8, 0.5, ["Analisis Korelasi Daerah"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide7, 1.2, 2.7, 4.8, 3.6, [
    "Blue Ocean Strategy: Koperasi Desa diposisikan di zona dengan persaingan rendah (korelasi: -0.2843), bertindak sebagai jangkar logistik lokal.",
    "Berdasarkan analisis statistik BPS, program KDKMP sukses menyasar Kabupaten/Kota dengan daya beli menengah ke bawah yang belum dimasuki ritel modern swasta.",
    "Mengurangi risiko kegagalan usaha akibat persaingan langsung dengan korporasi ritel raksasa."
], font_size=13, color=DARK_TEXT)

# Right Column (Embed Image)
plot_path = 'laporan-dan-visual/correlation_analysis.png'
if os.path.exists(plot_path):
    slide7.shapes.add_picture(plot_path, Inches(6.9), Inches(1.8), width=Inches(5.6), height=Inches(4.8))
else:
    add_card(slide7, 6.9, 1.8, 5.6, 4.8, CARD_BG)
    add_text_box(slide7, 7.3, 3.5, 4.8, 0.5, ["[ Grafik Korelasi Spasial ]"], font_size=16, is_bold=True, color=SLATE_GREY, align=PP_ALIGN.CENTER)


# ----------------- SLIDE 8: VISUALIZATIONS -----------------
slide8 = prs.slides.add_slide(slide_layout)
set_slide_background(slide8, WHITE)
add_header(slide8, "Visualisasi Spasial", "Peta Interaktif Skala Nasional & Regional")

# Left Column (District Map)
add_card(slide8, 0.8, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide8, 1.2, 2.1, 4.8, 0.5, ["District National Map (Makro)"], font_size=18, is_bold=True, color=EMERALD)
add_bullet_list(slide8, 1.2, 2.7, 4.8, 3.6, [
    "Menampilkan data makro sebaran tingkat Kabupaten/Kota se-Indonesia.",
    "Ukuran Lingkaran: Mewakili total Koperasi Desa yang terbentuk di daerah tersebut.",
    "Warna Lingkaran: Mewakili tingkat kekuatan daya beli BPS (Kuning = Rendah, Merah = Tinggi).",
    "Membantu pengambil kebijakan melihat sebaran program nasional dalam sekali lihat."
], font_size=12, color=DARK_TEXT)

# Right Column (Regional Map)
add_card(slide8, 6.9, 1.8, 5.6, 4.8, CARD_BG)
add_text_box(slide8, 7.3, 2.1, 4.8, 0.5, ["Detailed Regional Map (Mikro)"], font_size=18, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide8, 7.3, 2.7, 4.8, 3.6, [
    "Menampilkan peta detail level jalan raya menggunakan MarkerCluster.",
    "Fokus Wilayah: DKI Jakarta (perkotaan padat) dan Jawa Timur (sebaran koperasi terbanyak).",
    "Marker Koperasi Desa (Merah) di-overlay dengan Indomaret (Biru) dan Alfamart (Oranye).",
    "Berguna untuk analisis mikro radius persaingan tingkat kelurahan."
], font_size=12, color=DARK_TEXT)


# ----------------- SLIDE 9: STRATEGIC RECOMMENDATIONS -----------------
slide9 = prs.slides.add_slide(slide_layout)
set_slide_background(slide9, WHITE)
add_header(slide9, "Rekomendasi Bisnis", "Langkah Strategis Berbasis Data")

# Card 1: Site Selection
add_card(slide9, 0.8, 1.8, 3.6, 4.8, CARD_BG)
add_text_box(slide9, 1.1, 2.1, 3.0, 0.4, ["📍 1. Site Selection"], font_size=16, is_bold=True, color=DARK_BLUE)
add_bullet_list(slide9, 1.1, 2.7, 3.0, 3.6, [
    "Gunakan analisis radius 2 KM untuk mendeteksi 'desa kosong' (daya beli ada, kompetitor ritel swasta 0).",
    "Fokuskan pembangunan gerai Kopdes baru di zona tersebut untuk jaminan pasar monopoli lokal."
], font_size=11, color=DARK_TEXT)

# Card 2: Partnership
add_card(slide9, 4.8, 1.8, 3.6, 4.8, CARD_BG)
add_text_box(slide9, 5.1, 2.1, 3.0, 0.4, ["🤝 2. Kemitraan Ritel"], font_size=16, is_bold=True, color=EMERALD)
add_bullet_list(slide9, 5.1, 2.7, 3.0, 3.6, [
    "Di daerah perkotaan yang padat kompetitor swasta, jangan lakukan perang harga ritel.",
    "Ubah Kopdes menjadi supplier produk segar lokal perdesaan untuk rak-rak ritel Alfamart/Indomaret."
], font_size=11, color=DARK_TEXT)

# Card 3: Supply Chain
add_card(slide9, 8.8, 1.8, 3.6, 4.8, CARD_BG)
add_text_box(slide9, 9.1, 2.1, 3.0, 0.4, ["🚚 3. Hub Logistik"], font_size=16, is_bold=True, color=CORAL)
add_bullet_list(slide9, 9.1, 2.7, 3.0, 3.6, [
    "Gunakan Kopdes daerah pelosok berdaya beli rendah sebagai hub pengumpul komoditas tani/nelayan.",
    "Kirim langsung ke Kopdes kota berdaya beli tinggi (B2B Supply Chain) untuk memotong tengkulak."
], font_size=11, color=DARK_TEXT)


# ----------------- SLIDE 10: CONCLUSION & ROADMAP -----------------
slide10 = prs.slides.add_slide(slide_layout)
set_slide_background(slide10, DARK_BLUE)

# Cover-style Header
title_box = slide10.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8))
tf_title = title_box.text_frame
p_title = tf_title.paragraphs[0]
p_title.text = "Kesimpulan & Peta Jalan"
p_title.font.name = FONT_TITLE
p_title.font.size = Pt(28)
p_title.font.bold = True
p_title.font.color.rgb = LIGHT_TEXT

# Left Column (Conclusion)
add_card(slide10, 0.8, 1.8, 5.6, 4.8, DARK_BLUE)
add_text_box(slide10, 1.2, 2.1, 4.8, 0.5, ["Kesimpulan Utama"], font_size=18, is_bold=True, color=SKY_BLUE)
add_bullet_list(slide10, 1.2, 2.7, 4.8, 3.6, [
    "Koperasi Desa Merah Putih berada di jalur strategis yang benar dengan berfokus pada underserved markets di perdesaan.",
    "Data geotagging spasial SIMKOPDES memiliki akurasi yang luar biasa tinggi (99,99%), menunjukkan kedisplinan pelaporan yang baik.",
    "Pemanfaatan data geomarketing ini membantu meminimalkan risiko bisnis koperasi di lapangan."
], font_size=13, color=LIGHT_TEXT)

# Right Column (Roadmap)
add_card(slide10, 6.9, 1.8, 5.6, 4.8, DARK_BLUE)
add_text_box(slide10, 7.3, 2.1, 4.8, 0.5, ["Peta Jalan Pengembangan"], font_size=18, is_bold=True, color=EMERALD)
add_bullet_list(slide10, 7.3, 2.7, 4.8, 3.6, [
    "Tahap 1 (Selesai): Pemetaan spasial sebaran ritel kompetitor swasta dan daya beli daerah secara nasional.",
    "Tahap 2 (Berikutnya): Menggabungkan data performa omzet internal Koperasi Desa untuk mengukur korelasi nyata persaingan.",
    "Tahap 3 (Masa Depan): Implementasi model predictive analytics untuk menentukan kelayakan finansial sebelum gerai didirikan."
], font_size=13, color=LIGHT_TEXT)

# Save presentation
output_pptx = 'laporan-dan-visual/deck.pptx'
prs.save(output_pptx)
print(f"Saved PPTX to {output_pptx}")
