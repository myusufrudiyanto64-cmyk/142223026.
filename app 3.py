import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Laporan PKL – Analisis Perawatan Hoist Crane",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1e3a5f 0%, #2d6a9f 100%);
        padding: 2rem; border-radius: 12px; margin-bottom: 1.5rem;
        color: white; text-align: center;
    }
    .main-header h1 { font-size: 1.8rem; margin: 0; font-weight: 700; }
    .main-header p  { font-size: 0.95rem; margin: 0.4rem 0 0; opacity: 0.85; }
    .metric-card {
        background: white; padding: 1.2rem; border-radius: 10px;
        border-left: 5px solid #2d6a9f; box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        text-align: center;
    }
    .metric-card h3 { color: #2d6a9f; font-size: 2rem; margin: 0; }
    .metric-card p  { color: #555; font-size: 0.85rem; margin: 0.3rem 0 0; }
    .section-title {
        color: #1e3a5f; font-size: 1.3rem; font-weight: 700;
        border-bottom: 3px solid #2d6a9f; padding-bottom: 0.4rem; margin-bottom: 1rem;
    }
    .risk-tinggi  { background:#fee2e2; border-left:4px solid #dc2626; padding:0.6rem 1rem; border-radius:6px; margin:4px 0; }
    .risk-sedang  { background:#fef3c7; border-left:4px solid #d97706; padding:0.6rem 1rem; border-radius:6px; margin:4px 0; }
    .info-box {
        background:#eff6ff; border:1px solid #bfdbfe; border-radius:8px;
        padding:1rem 1.2rem; margin-bottom:1rem;
    }
</style>
""", unsafe_allow_html=True)

# ── Data ─────────────────────────────────────────────────────────────────────

# Tabel 5 – Jam Kerja
df_jam = pd.DataFrame({
    "No": list(range(1, 9)),
    "Hari": ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu","Tanggal Merah"],
    "Jam Kerja": ["08.00–16.00 WIB","08.00–16.00 WIB","08.00–16.00 WIB",
                  "08.00–16.00 WIB","08.00–16.00 WIB","08.00–13.00 WIB","-","-"],
    "Keterangan": ["Hari kerja (shift pagi)","Hari kerja (shift pagi)",
                   "Hari kerja (shift pagi)","Hari kerja (shift pagi)",
                   "Hari kerja (shift pagi)","Hari kerja (shift pagi)","Libur","Libur"],
})

# Tabel 6 – Produk
df_produk = pd.DataFrame({
    "No.": list(range(1, 6)),
    "Kategori Produk": ["Bolts (Baut)","Nuts (Mur)","Washers (Ring)","Screws (Sekrup)",
                        "Heavy Equipment & Custom Order"],
    "Jenis Produk": [
        "Hexagon Head Bolts, Stud Bolts, Anchor Bolts, TC Bolts, Socket Screws, Flange Bolts, Carriage Bolts",
        "Hexagon Nuts, Flange Nuts, Heavy Hex Nuts",
        "Flat Washer, Spring Washer, Lock Washer",
        "Self Drilling Screws, Drywall Screws, Self Tapping Screws, Machine Screws",
        "Produk khusus sesuai spesifikasi pelanggan (Stainless Steel & High Strength Alloy)",
    ],
})

# Tabel 7 – Log kerusakan
df_log = pd.DataFrame({
    "No": list(range(1, 47)),
    "Kegiatan / Permasalahan": [
        "Hoist crane mati total; kabel push button ketarik putus",
        "Hoist crane mati total; MCB kontrol trip",
        "Panel berasap, trafo terbakar",
        "Kabel konslet dan arah utara bermasalah, platina kontaktor aus",
        "Trafo terbakar",
        "Arah barat-timur bermasalah",
        "Motor samping lepas",
        "Hoist crane mati",
        "Hoist Crane mati",
        "Motor samping lepas",
        "Hoist crane konslet",
        "Hoist crane arah selatan tidak bisa",
        "Overhoul motor hoist crane hotdip",
        "Arah naik rewel",
        "Hoist Crane kanan kiri bermasalah",
        "Motor samping mati sebelah",
        "Progres pemasangan motor traveling",
        "Roda Hoist crane anjlok",
        "Hoist Crane mati",
        "Naik turun mati; trip overload platina kontaktor aus",
        "Arah timur barat macet; kabel motor putus 1",
        "Push button rusak",
        "Motor samping mati 1; kabel putus 1",
        "Progres lepas Motor samping",
        "Kabel power konslet",
        "Kabel power konslet",
        "Copot motor samping yang akan diganti",
        "Preparing motor yang akan dipasang",
        "Motor samping lepas",
        "Progres penggantian motor",
        "Hoist Crane mati",
        "Kabel power putus 1 phase",
        "Naik turun tidak bias",
        "Motor samping suara kasar",
        "Motor naik turun bermasalah",
        "4 arah tidak bias",
        "Kabel power putus ketarik",
        "Hoist Crane mati",
        "Hoist Crane mati",
        "Motor samping mati 1",
        "Overhoul motor samping",
        "Naik turun tidak bias",
        "Hoist Crane mati",
        "Tombol bermasalah",
        "Hoist Crane mati dan naik turun melorot",
        "Progress penggantian set kabel & push button baru",
    ],
    "Tindakan": [
        "Cek voltase power dan kontrol; perbaikan kabel push button yang putus",
        "Cek voltase power dan kontrol; perbaikan kabel kontrol yang terkelupas",
        "Cek panel, lepas trafo yang terbakar",
        "Perbaikan kabel konslet dan ganti kontaktor arah utara",
        "Pasang trafo",
        "As dinamo patah, bongkar dynamo",
        "Tap ulang lubang baut dan pasang dynamo",
        "Trip MCB, cek panel, perbaikan kabel konslet",
        "Sambung kabel power putus 1 phase",
        "Pasang motor samping",
        "Cek dan perbaikan kabel trafo",
        "Perbaikan kabel push button putus",
        "Overhoul motor",
        "Perbaikan kabel push button arah naik ketarik",
        "Pengajuan penggantian roda gigi dan Motor traveling",
        "Sambung kabel motor putus; kondisi balak sudah tidak layak",
        "Pemasangan motor traveling",
        "Pengajuan penggantian unit set balak, roda, motor samping",
        "Perbaikan kabel kontrol yang konslet",
        "Ganti kontaktor SC N1 220v",
        "Sambung kabel",
        "Ganti dan pasang push button COB-63",
        "Sambung kabel",
        "On progress",
        "Sambung kembali kabel",
        "Sambung kembali kabel, rakit motor hotdip",
        "Copot motor samping",
        "Persiapan motor baru",
        "Progres lepas motor samping dan dudukan untuk penggantian unit baru",
        "Pengelasan dan pemasangan 2 unit motor samping baru",
        "Perbaikan kabel konslet",
        "Penggantian 20m kabel power 4x4mm²",
        "Penggantian kampas Hoist Crane",
        "Bongkar dan las ulang dudukan motor",
        "Bongkar dan overhoul di bengkel; menunggu sparepart",
        "Perbaikan kabel kontrol putus dan ganti push button pecah",
        "Perbaikan dan penggantian kabel 5 meter 4x4mm²",
        "Ganti dan pasang power connector KYEC 1 set",
        "Perbaikan kabel konslet",
        "Bongkar dan lepas motor untuk penggantian gear; belum selesai",
        "On progress",
        "Perbaikan kabel overload putus",
        "Perbaikan kabel kontrol konslet",
        "Pengecekan tombol remote dan pengajuan penggantian kabel dan push button",
        "Perbaikan kabel konslet dan setel kampas",
        "Pemasangan set kabel dan push button baru",
    ],
})

# Tabel 8 – Kategori kerusakan
df_kat = pd.DataFrame({
    "No.": [1, 2, 3, 4],
    "Kategori Kerusakan": [
        "Sistem Kelistrikan & Kontrol",
        "Sistem Penggerak (Motor/Dinamo)",
        "Sistem Mekanik",
        "Overhaul & Penggantian Unit Terencana",
    ],
    "Jenis Kerusakan Utama": [
        "Kabel konslet/putus, MCB trip, kontaktor aus, trafo terbakar, push button rusak",
        "Dinamo lepas, dinamo mati, kabel dinamo putus, bearing aus",
        "Roda gigi aus, kampas rem habis, roda anjlok",
        "Overhaul dinamo, persiapan unit baru",
    ],
    "Jumlah": [24, 14, 5, 3],
    "Persentase": ["52,2%", "30,4%", "10,9%", "6,5%"],
})

# Tabel 9 – Komponen
df_komp = pd.DataFrame({
    "No.": list(range(1, 6)),
    "Komponen": [
        "Kabel listrik (power & kontrol)",
        "Motor listrik (dinamo)",
        "Kontaktor & komponen panel",
        "Sistem mekanik (roda, kampas, roda gigi)",
        "Push button & pendant control",
    ],
    "Jumlah Kasus": [15, 14, 7, 5, 4],
    "Persentase": ["32,6%", "30,4%", "15,2%", "10,9%", "8,7%"],
    "Penyebab Dominan": [
        "Tidak ada proteksi routing; tertarik/terjepit komponen bergerak",
        "Baut pengikat longgar; tidak ada PM untuk pengencangan berkala",
        "Frekuensi switching tinggi; beban lebih pada trafo kontrol",
        "Keausan normal tanpa PM; overload berulang",
        "Operator menarik crane melalui kabel pendant (tidak sesuai SOP)",
    ],
})

# Tabel 14 – Jenis CM
df_cm = pd.DataFrame({
    "Jenis": ["Immediate CM (Darurat)", "Deferred CM (Overhaul)"],
    "Jumlah": [41, 5],
    "Persen": [89.1, 10.9],
})

# Tabel 15 – Strategi
df_strat = pd.DataFrame({
    "Strategi": [
        "Breakdown / Corrective",
        "Preventive Maintenance",
        "Predictive Maintenance",
        "Total Productive Maintenance (TPM)",
        "Reliability-Centered Maintenance (RCM)",
    ],
    "Basis Tindakan": [
        "Setelah kerusakan terjadi",
        "Jadwal berkala (waktu/pemakaian)",
        "Kondisi aktual peralatan (sensor/vibration)",
        "Seluruh organisasi terlibat aktif",
        "Analisis mode kegagalan (FMEA)",
    ],
    "Keunggulan": [
        "Biaya perencanaan rendah; sederhana",
        "Mengurangi downtime; memperpanjang umur pakai komponen",
        "Efisien; hanya dilakukan saat tanda kerusakan terdeteksi",
        "Meningkatkan OEE; operator ikut bertanggung jawab",
        "Terstruktur; berbasis risiko dan keandalan system",
    ],
    "Kelemahan": [
        "Downtime tidak terprediksi; biaya darurat tinggi",
        "Biaya inspeksi rutin; risiko mengganti komponen masih layak",
        "Butuh alat monitoring khusus dan SDM terlatih",
        "Perubahan budaya kerja; pelatihan intensif semua lini",
        "Kompleks; butuh data historis lengkap dan waktu analisis panjang",
    ],
})

# Tabel 16 – Risiko K3
df_k3 = pd.DataFrame({
    "No": list(range(1, 8)),
    "Kegiatan Perawatan": [
        "Perbaikan komponen kelistrikan (kontaktor, MCB, kabel, trafo)",
        "Penggantian wire rope pada drum",
        "Inspeksi struktur girder dan runway di ketinggian",
        "Penggantian kampas rem (brake pad)",
        "Pelumasan gearbox dan wire rope",
        "Pengujian fungsi limit switch dan overload protection",
        "Seluruh kegiatan perawatan di area produksi (lingkungan bising)",
    ],
    "Identifikasi Bahaya": [
        "Sengatan listrik akibat kontak bertegangan 380V",
        "Terpukul/tergores wire rope; jari terjepit drum",
        "Terjatuh dari ketinggian (>5 meter)",
        "Paparan debu asbestos; terjepit mekanisme rem",
        "Terpeleset tumpahan oli; paparan bahan kimia",
        "Crane bergerak tidak terkendali saat pengujian",
        "Paparan kebisingan mesin produksi (>85 dB)",
    ],
    "Potensi Dampak": [
        "Kematian / luka bakar berat",
        "Luka sayat / amputasi jari",
        "Kematian / cacat permanen",
        "Gangguan pernafasan jangka panjang",
        "Luka memar / iritasi kulit dan mata",
        "Luka benturan berat / patah tulang",
        "Gangguan pendengaran permanen (NIHL)",
    ],
    "S": [5, 4, 5, 3, 2, 4, 3],
    "L": [3, 3, 2, 3, 4, 2, 5],
    "R": [15, 12, 10, 9, 8, 8, 15],
    "Tingkat Risiko": ["Tinggi","Sedang","Sedang","Sedang","Sedang","Sedang","Tinggi"],
    "Pengendalian Risiko": [
        "Prosedur LOTO wajib; sarung tangan isolasi 1000V; izin kerja listrik",
        "Sarung tangan anti-potong; LOTO; dua orang teknisi",
        "Full body harness; anchor point tersertifikasi; buddy system",
        "Masker respirator N95; LOTO sebelum pengujian rem",
        "Sarung tangan nitrile; kacamata safety; bersihkan tumpahan",
        "Pasang barrier; komunikasi radio antar teknisi",
        "Earplug wajib; rotasi kerja batasi durasi paparan",
    ],
})

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏭 Navigasi")
    menu = st.radio("Pilih Halaman", [
        "🏠 Beranda",
        "📋 Profil PKL",
        "⚙️ Data Kerusakan",
        "🔍 Analisis 5-Why",
        "📊 Perbandingan Strategi",
        "⚠️ Analisis Risiko K3",
    ])
    st.markdown("---")
    st.markdown("""
    **Mahasiswa:** Muhammad Yusuf Rudiyanto  
    **NIM:** 142223026  
    **Pembimbing:** Moch. Anshori, S.T., M.T.  
    **Prodi:** Teknik Industri  
    """)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 1 – BERANDA
# ══════════════════════════════════════════════════════════════════════════════
if menu == "🏠 Beranda":
    st.markdown("""
    <div class="main-header">
        <h1>🏭 Dashboard Laporan PKL</h1>
        <p>Analisis Sistem Perawatan Hoist Crane &nbsp;|&nbsp; Teknik Industri</p>
    </div>
    """, unsafe_allow_html=True)

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card"><h3>46</h3><p>Total Kejadian Kerusakan</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><h3>89,1%</h3><p>Immediate Corrective Maintenance</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><h3>52,2%</h3><p>Kerusakan Sistem Kelistrikan</p></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card"><h3>4</h3><p>Kategori Kerusakan Utama</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<p class="section-title">Distribusi Kategori Kerusakan</p>', unsafe_allow_html=True)
        fig_pie = px.pie(
            df_kat, values="Jumlah", names="Kategori Kerusakan",
            color_discrete_sequence=["#1e3a5f","#2d6a9f","#60a5fa","#93c5fd"],
            hole=0.4,
        )
        fig_pie.update_traces(textinfo="percent+label")
        fig_pie.update_layout(showlegend=False, margin=dict(t=10,b=10))
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_b:
        st.markdown('<p class="section-title">Frekuensi Kerusakan per Komponen</p>', unsafe_allow_html=True)
        fig_bar = px.bar(
            df_komp.sort_values("Jumlah Kasus"),
            x="Jumlah Kasus", y="Komponen", orientation="h",
            color="Jumlah Kasus",
            color_continuous_scale=["#93c5fd","#1e3a5f"],
            text="Jumlah Kasus",
        )
        fig_bar.update_traces(textposition="outside")
        fig_bar.update_layout(coloraxis_showscale=False, margin=dict(t=10,b=10), yaxis_title="")
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown('<p class="section-title">Jenis Corrective Maintenance</p>', unsafe_allow_html=True)
    fig_cm = px.bar(
        df_cm, x="Jenis", y="Jumlah",
        color="Jenis",
        color_discrete_sequence=["#dc2626","#2d6a9f"],
        text="Persen",
    )
    fig_cm.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig_cm.update_layout(showlegend=False, margin=dict(t=10,b=10), xaxis_title="", yaxis_title="Jumlah Kasus")
    st.plotly_chart(fig_cm, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 2 – PROFIL PKL
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📋 Profil PKL":
    st.markdown('<h2 class="section-title">📋 Profil Praktik Kerja Lapangan</h2>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="info-box">
        <b>👤 Data Mahasiswa</b><br><br>
        <b>Nama:</b> Muhammad Yusuf Rudiyanto<br>
        <b>NIM:</b> 142223026<br>
        <b>Program Studi:</b> Teknik Industri
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="info-box">
        <b>👨‍🏫 Pembimbing</b><br><br>
        <b>Pembimbing Lapangan:</b> Agus Setiawan<br>
        <b>Dosen Pembimbing:</b> Moch. Anshori, S.T., M.T.<br>
        <b>Kaprodi:</b> Ir. Ika Widya Ardhyani, S.T., M.T.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<p class="section-title">Jadwal Kerja</p>', unsafe_allow_html=True)
        st.dataframe(df_jam, use_container_width=True, hide_index=True)

    st.markdown('<p class="section-title">Kategori Produk Perusahaan</p>', unsafe_allow_html=True)
    st.dataframe(df_produk, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 3 – DATA KERUSAKAN
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "⚙️ Data Kerusakan":
    st.markdown('<h2 class="section-title">⚙️ Data Kerusakan Hoist Crane</h2>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📝 Log Kerusakan", "📊 Kategori Kerusakan", "🔩 Analisis Komponen"])

    with tab1:
        st.markdown(f"**Total: {len(df_log)} kejadian kerusakan tercatat**")
        search = st.text_input("🔍 Cari kerusakan/tindakan…")
        if search:
            mask = (df_log["Kegiatan / Permasalahan"].str.contains(search, case=False) |
                    df_log["Tindakan"].str.contains(search, case=False))
            st.dataframe(df_log[mask], use_container_width=True, hide_index=True)
        else:
            st.dataframe(df_log, use_container_width=True, hide_index=True)

    with tab2:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.dataframe(df_kat, use_container_width=True, hide_index=True)
        with col2:
            fig = px.bar(
                df_kat, x="Jumlah", y="Kategori Kerusakan",
                orientation="h", text="Jumlah",
                color="Jumlah", color_continuous_scale=["#93c5fd","#1e3a5f"],
            )
            fig.update_traces(textposition="outside")
            fig.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Jumlah Kasus")
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.dataframe(df_komp[["No.","Komponen","Jumlah Kasus","Persentase"]], use_container_width=True, hide_index=True)
        with col2:
            fig2 = px.pie(
                df_komp, values="Jumlah Kasus", names="Komponen",
                color_discrete_sequence=px.colors.sequential.Blues_r,
                hole=0.35,
            )
            fig2.update_traces(textinfo="percent+label")
            fig2.update_layout(showlegend=False)
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown('<p class="section-title">Penyebab Dominan per Komponen</p>', unsafe_allow_html=True)
        st.dataframe(df_komp[["Komponen","Penyebab Dominan"]], use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 4 – ANALISIS 5-WHY
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "🔍 Analisis 5-Why":
    st.markdown('<h2 class="section-title">🔍 Analisis Akar Masalah – Metode 5-Why</h2>', unsafe_allow_html=True)

    # Build data
    data_5why = {
        "Sistem Kelistrikan & Kontrol": {
            "Kabel listrik sering konslet dan putus": [
                "Kabel tidak terlindungi dan tertarik oleh gerakan crane atau operator",
                "Tidak ada pelindung routing kabel (cable tray/conduit) pada unit hoist crane",
                "Belum ada standar pemasangan dan inspeksi berkala kondisi kabel",
                "Sistem perawatan masih bersifat reaktif, tidak ada PM terjadwal untuk kabel",
                "—",
            ],
            "MCB kontrol sering trip": [
                "Terjadi arus lebih akibat kabel konslet atau beban berlebih",
                "Tidak ada pengecekan rutin kondisi kabel dan beban rangkaian kontrol",
                "Tidak ada jadwal PM yang mencakup pemeriksaan sistem kelistrikan",
                "—", "—",
            ],
            "Kontaktor cepat aus dan terbakar": [
                "Frekuensi switching sangat tinggi akibat operasi jogging oleh operator",
                "Tidak ada SOP yang membatasi frekuensi operasi switching",
                "Operator tidak mendapat pelatihan teknis dampak jogging terhadap kontaktor",
                "—", "—",
            ],
            "Trafo kontrol 380/220V terbakar": [
                "Trafo menanggung beban berlebih (overload) secara terus-menerus",
                "Kapasitas trafo tidak dievaluasi ulang seiring peningkatan beban operasional",
                "Tidak ada pemantauan suhu dan beban trafo secara berkala",
                "—", "—",
            ],
            "Push button dan kabel pendant rusak/putus": [
                "Operator menarik posisi crane melalui kabel pendant, bukan melalui tombol",
                "Tidak ada SOP yang melarang penggunaan kabel pendant sebagai pegangan",
                "Pelatihan operator tidak mencakup prosedur penggunaan yang benar",
                "—", "—",
            ],
        },
        "Sistem Penggerak (Motor/Dinamo)": {
            "Dinamo/motor lepas dari dudukan": [
                "Baut pengikat dudukan motor longgar akibat getaran operasional",
                "Tidak ada jadwal PM untuk pengecekan dan pengencangan torsi baut dudukan",
                "Belum ada program PM terstruktur untuk seluruh unit hoist crane",
                "Sistem perawatan yang berjalan masih sepenuhnya reaktif",
                "—",
            ],
            "Dinamo/motor mati total": [
                "Kabel dinamo putus atau belitan terbakar akibat overload",
                "Kondisi kabel dan belitan motor tidak dipantau secara berkala",
                "Tidak ada jadwal inspeksi kondisi motor sebelum mencapai titik kritis",
                "—", "—",
            ],
            "Kabel dinamo putus (kehilangan 1 phase)": [
                "Kabel tertarik atau terjepit saat motor bergerak/bergetar",
                "Tidak ada pelindung dan pengikat kabel (strain relief) pada jalur kabel motor",
                "Standar routing kabel motor belum ditetapkan",
                "—", "—",
            ],
            "Bearing motor aus menyebabkan kerusakan lanjutan": [
                "Pelumasan bearing tidak dilakukan secara rutin",
                "Tidak ada jadwal penggantian grease bearing dalam program PM",
                "Komponen ini tidak masuk dalam checklist inspeksi bulanan",
                "—", "—",
            ],
        },
        "Sistem Mekanik": {
            "Roda gigi (gearbox) aus": [
                "Pelumasan oli gearbox tidak dilakukan sesuai jadwal",
                "Tidak ada jadwal penggantian oli gearbox yang terdokumentasi",
                "Pemeliharaan sistem mekanik belum masuk dalam program PM terjadwal",
                "—", "—",
            ],
            "Kampas rem hoist habis menyebabkan beban melorot": [
                "Kampas rem tidak diperiksa ketebalannya secara berkala",
                "Tidak ada standar minimum ketebalan kampas yang dijadikan acuan penggantian",
                "Pemeriksaan kampas rem tidak tercantum dalam checklist inspeksi rutin",
                "—", "—",
            ],
            "Roda trolley anjlok dari rel": [
                "Roda mengalami keausan flens sehingga tidak dapat menahan posisi di rel",
                "Kondisi dan diameter roda tidak diperiksa secara berkala",
                "Tidak ada jadwal inspeksi alignment rel dan kondisi roda dalam program PM",
                "—", "—",
            ],
        },
    }

    kategori = st.selectbox("Pilih Kategori Masalah", list(data_5why.keys()))
    masalah  = st.selectbox("Pilih Potensi Kendala",  list(data_5why[kategori].keys()))
    whys     = data_5why[kategori][masalah]

    st.markdown(f"""
    <div class="info-box">
    <b>🎯 Potensi Kendala:</b> {masalah}
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(5)
    labels = ["Why 1","Why 2","Why 3","Why 4","Why 5"]
    colors = ["#dbeafe","#bfdbfe","#93c5fd","#60a5fa","#3b82f6"]
    for i, (col, why, lbl, clr) in enumerate(zip(cols, whys, labels, colors)):
        with col:
            if why != "—":
                st.markdown(f"""
                <div style="background:{clr};padding:1rem;border-radius:8px;min-height:120px;
                            color:{'#1e3a5f' if i<3 else 'white'};font-size:0.85rem;">
                <b>{lbl}</b><br><br>{why}
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background:#f1f5f9;padding:1rem;border-radius:8px;min-height:120px;
                            color:#aaa;font-size:0.85rem;text-align:center;">
                <b>{lbl}</b><br><br>–
                </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 5 – PERBANDINGAN STRATEGI
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📊 Perbandingan Strategi":
    st.markdown('<h2 class="section-title">📊 Perbandingan Strategi Maintenance</h2>', unsafe_allow_html=True)
    st.dataframe(df_strat, use_container_width=True, hide_index=True)

    st.markdown('<p class="section-title">Skor Kualitatif Perbandingan Strategi</p>', unsafe_allow_html=True)
    skor = pd.DataFrame({
        "Strategi": df_strat["Strategi"],
        "Kemudahan Implementasi": [5, 4, 2, 2, 1],
        "Efektivitas Mencegah Downtime": [1, 4, 5, 5, 5],
        "Biaya Jangka Pendek": [4, 3, 3, 2, 2],
        "Kesiapan SDM": [5, 4, 2, 1, 1],
    })
    fig = go.Figure()
    for col in skor.columns[1:]:
        fig.add_trace(go.Bar(name=col, x=skor["Strategi"], y=skor[col]))
    fig.update_layout(
        barmode="group", xaxis_title="", yaxis_title="Skor (1–5)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        margin=dict(t=40),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="info-box">
    <b>💡 Rekomendasi:</b> Berdasarkan kondisi perawatan yang masih sepenuhnya reaktif, 
    penerapan <b>Preventive Maintenance (PM)</b> terjadwal merupakan langkah pertama yang 
    paling realistis dan berdampak besar, sebelum bertransisi ke strategi Predictive atau RCM 
    yang membutuhkan infrastruktur data lebih matang.
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# HALAMAN 6 – ANALISIS RISIKO K3
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "⚠️ Analisis Risiko K3":
    st.markdown('<h2 class="section-title">⚠️ Analisis Risiko K3 – Hoist Crane</h2>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    tinggi  = len(df_k3[df_k3["Tingkat Risiko"]=="Tinggi"])
    sedang  = len(df_k3[df_k3["Tingkat Risiko"]=="Sedang"])
    with col1:
        st.markdown(f'<div class="metric-card"><h3 style="color:#dc2626">{tinggi}</h3><p>Risiko Tinggi</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><h3 style="color:#d97706">{sedang}</h3><p>Risiko Sedang</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="metric-card"><h3>0</h3><p>Risiko Rendah</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Heatmap-style scatter
    st.markdown('<p class="section-title">Risk Matrix (Severity × Likelihood)</p>', unsafe_allow_html=True)
    color_map = {"Tinggi": "#dc2626", "Sedang": "#d97706"}
    fig_scatter = px.scatter(
        df_k3, x="S", y="L", size="R", color="Tingkat Risiko",
        color_discrete_map=color_map,
        hover_name="Kegiatan Perawatan",
        hover_data={"R": True, "Potensi Dampak": True},
        labels={"S":"Severity","L":"Likelihood"},
        size_max=40,
    )
    fig_scatter.update_layout(
        xaxis=dict(range=[0, 6], dtick=1),
        yaxis=dict(range=[0, 6], dtick=1),
        margin=dict(t=10),
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown('<p class="section-title">Detail Identifikasi Bahaya & Pengendalian</p>', unsafe_allow_html=True)
    for _, row in df_k3.iterrows():
        cls = "risk-tinggi" if row["Tingkat Risiko"]=="Tinggi" else "risk-sedang"
        badge = "🔴" if row["Tingkat Risiko"]=="Tinggi" else "🟡"
        st.markdown(f"""
        <div class="{cls}">
        <b>{badge} No.{row['No']} – {row['Kegiatan Perawatan']}</b><br>
        <b>Bahaya:</b> {row['Identifikasi Bahaya']}<br>
        <b>Dampak:</b> {row['Potensi Dampak']}<br>
        <b>Skor Risiko:</b> S={row['S']} × L={row['L']} = <b>R={row['R']} ({row['Tingkat Risiko']})</b><br>
        <b>Pengendalian:</b> {row['Pengendalian Risiko']}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="info-box">
    <b>📌 Matriks Risiko:</b><br>
    🔴 <b>Tinggi (R = 13–25):</b> Tindakan segera diperlukan<br>
    🟡 <b>Sedang (R = 5–12):</b> Pengendalian diperlukan dalam waktu dekat<br>
    🟢 <b>Rendah (R = 1–4):</b> Terima risiko dengan pemantauan rutin
    </div>
    """, unsafe_allow_html=True)
