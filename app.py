import html
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="GameScope | Video Game Sales",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- TEMA VISUAL --------------------------------
# Gaya terinspirasi antarmuka platform game: gelap, biru, dan aksen cyan.
# Tidak menggunakan logo atau aset resmi Steam.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #0b1420;
        --panel: #111e2d;
        --panel-2: #17283a;
        --line: rgba(145, 184, 210, .16);
        --blue: #1a9fff;
        --cyan: #66c0f4;
        --text: #e8f1f8;
        --muted: #9bb0c2;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background:
            radial-gradient(ellipse at 8% 0%, rgba(26,159,255,.13), transparent 34%),
            radial-gradient(ellipse at 95% 12%, rgba(102,192,244,.08), transparent 28%),
            linear-gradient(145deg, #09121d 0%, #0b1724 52%, #0d1b2a 100%);
        color: var(--text);
    }
    [data-testid="stHeader"] { background: rgba(8, 17, 28, .78); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101e2d 0%, #0b1622 100%);
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] * { color: #dce9f4; }
    [data-testid="stSidebar"] input, [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #17283a;
        border-color: rgba(102,192,244,.25);
    }
    .block-container { max-width: 1500px; padding-top: 2rem; padding-bottom: 3rem; }
    h1, h2, h3 { color: #f2f7fb !important; letter-spacing: -.025em; }
    h2, h3 { margin-top: .35rem; }
    p, li, label, [data-testid="stMarkdownContainer"] { color: #c8d6e2; }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(24,44,64,.98), rgba(15,30,45,.98));
        border: 1px solid rgba(102,192,244,.20);
        border-radius: 14px;
        padding: 17px 18px;
        min-height: 116px;
        box-shadow: 0 8px 24px rgba(0,0,0,.18);
    }
    [data-testid="stMetricLabel"] p { color: #9eb5c8 !important; font-size: .83rem; }
    [data-testid="stMetricValue"] { color: #f4f9fd !important; font-weight: 800; }
    [data-testid="stMetricDelta"] { color: #66c0f4 !important; }
    [data-testid="stPlotlyChart"] {
        background: linear-gradient(145deg, rgba(17,31,46,.86), rgba(12,24,37,.86));
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 8px 8px 0 8px;
    }
    [data-testid="stExpander"] {
        background: rgba(18, 34, 50, .76);
        border: 1px solid var(--line);
        border-radius: 12px;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
    }
    div.stButton > button, div[data-testid="stDownloadButton"] button {
        background: linear-gradient(90deg, #087ec4, #1a9fff);
        color: white;
        border: 0;
        border-radius: 9px;
        font-weight: 700;
    }
    .hero {
        position: relative;
        overflow: hidden;
        padding: 30px 32px;
        margin: 0 0 20px 0;
        border: 1px solid rgba(102,192,244,.28);
        border-radius: 20px;
        background: linear-gradient(112deg, rgba(18,48,74,.98) 0%, rgba(16,75,112,.94) 52%, rgba(15,39,62,.98) 100%);
        box-shadow: 0 18px 44px rgba(0,0,0,.24);
    }
    .hero:after {
        content: 'GAME DATA';
        position: absolute;
        right: 28px;
        bottom: -15px;
        font-size: 4.5rem;
        font-weight: 800;
        letter-spacing: .08em;
        color: rgba(220,242,255,.055);
        pointer-events: none;
    }
    .hero-kicker { color: #9bdcff; font-size: .75rem; font-weight: 800; letter-spacing: .18em; text-transform: uppercase; }
    .hero-title { color: white; font-size: clamp(1.9rem, 4vw, 3.1rem); line-height: 1.12; font-weight: 800; margin: 9px 0 8px; }
    .hero-copy { color: #c4e1f3; font-size: .98rem; max-width: 760px; margin: 0; }
    .hero-tag {
        display: inline-block; margin-top: 18px; padding: 6px 11px;
        border-radius: 999px; color: #d9f1ff; background: rgba(5,20,33,.32);
        border: 1px solid rgba(174,224,255,.25); font-size: .75rem; font-weight: 700;
    }
    .section-kicker { color: #66c0f4; font-size: .72rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; margin-bottom: 4px; }
    .identity-card {
        background: linear-gradient(135deg, rgba(20,39,57,.96), rgba(14,29,44,.96));
        border: 1px solid rgba(102,192,244,.19); border-radius: 15px;
        padding: 17px 20px; margin: 0 0 18px 0;
    }
    .identity-label { color: #8faabd; text-transform: uppercase; font-size: .68rem; font-weight: 700; letter-spacing: .1em; }
    .identity-value { color: #f0f7fc; font-size: .92rem; font-weight: 650; margin: 3px 0 10px; }
    .source-note { color: #91aabd; font-size: .78rem; border-top: 1px solid var(--line); padding-top: 12px; margin-top: 15px; }
    .small-note { color: #91aabd; font-size: .78rem; }
    hr { border-color: var(--line) !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

PLOT_BG = "rgba(0,0,0,0)"
PLOT_FONT = "#dce8f2"
GRID_COLOR = "rgba(156,184,207,.13)"
STEAM_BLUE = "#66c0f4"
BLUE_PALETTE = ["#1a9fff", "#66c0f4", "#3b82b9", "#8cc9ef", "#23618d", "#a5d8f5", "#4c9bc8", "#17496f", "#78b9df", "#2d789f", "#b1def5", "#56a7d4"]


def style_chart(fig, height=430):
    """Terapkan format visual gelap yang konsisten pada grafik Plotly."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PLOT_BG,
        plot_bgcolor=PLOT_BG,
        font=dict(family="Inter, sans-serif", color=PLOT_FONT, size=12),
        title=dict(font=dict(size=17, color="#eff7fc"), x=0.02, xanchor="left"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=PLOT_FONT)),
        margin=dict(l=24, r=24, t=66, b=34),
        height=height,
        colorway=BLUE_PALETTE,
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, title_font_color="#b9cedd")
    fig.update_yaxes(showgrid=True, gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR, title_font_color="#b9cedd")
    return fig


@st.cache_data
def load_data():
    """Memuat dataset dan melakukan pembersihan ringan."""
    data = pd.read_csv("vgsales.csv")
    missing_info = {
        "year_missing": int(data["Year"].isna().sum()),
        "publisher_missing": int(data["Publisher"].isna().sum()),
    }
    data["Year"] = pd.to_numeric(data["Year"], errors="coerce")
    data["Publisher"] = data["Publisher"].fillna("Tidak diketahui")
    return data, missing_info


df, missing_info = load_data()

# ----------------------------- SIDEBAR -------------------------------------
with st.sidebar:
    st.markdown("## Penjualan Video Game")
    st.caption("Dashboard interaktif untuk eksplorasi dataset penjualan video game global (1980–2020).")
    st.divider()
    # Identitas Pembuat (Fixed / Tidak Bisa Diubah)
    creator_name = "Ismail Nur Hidayatulloh"
    creator_nim = "23090250006"
    creator_class = "3A Sains Data"
    creator_program = "Sains Data"
    creator_course = "Visualisasi Data"
    creator_campus = "UIN Salatiga"

    # Menampilkan Identitas
    st.sidebar.markdown("### IDENTITAS PEMBUAT")

    st.sidebar.markdown(f"""
    <div style="
        background-color: #172b3f;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #31516d;
        color: white;
        line-height: 1.8;
    ">
        <b>Nama:</b> {creator_name}<br>
        <b>NIM:</b> {creator_nim}<br>
        <b>Kelas:</b> {creator_class}<br>
        <b>Program Studi:</b> {creator_program}<br>
        <b>Mata Kuliah:</b> {creator_course}<br>
        <b>Perguruan Tinggi:</b> {creator_campus}
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.header("Filter Dashboard")
    valid_years = sorted(df["Year"].dropna().astype(int).unique())
    year_range = st.slider(
        "Rentang tahun rilis",
        min_value=int(min(valid_years)),
        max_value=int(max(valid_years)),
        value=(int(min(valid_years)), int(max(valid_years))),
    )
    genres = sorted(df["Genre"].dropna().unique())
    selected_genres = st.multiselect("Genre", genres, default=genres)
    platforms = sorted(df["Platform"].dropna().unique())
    selected_platforms = st.multiselect("Platform", platforms, default=platforms)
    include_unknown_year = st.checkbox(
        "Sertakan data tanpa tahun rilis",
        value=True,
        help="Jika dicentang, baris yang tahun rilisnya kosong ikut dihitung pada KPI dan grafik non-waktu.",
    )

# Filter tahun diterapkan secara konsisten. Tahun kosong hanya disertakan
# apabila pengguna mengaktifkan pilihan di sidebar.
year_mask = df["Year"].between(year_range[0], year_range[1])
if include_unknown_year:
    year_mask = year_mask | df["Year"].isna()

filtered = df[
    df["Genre"].isin(selected_genres)
    & df["Platform"].isin(selected_platforms)
    & year_mask
].copy()

if filtered.empty:
    st.markdown(
        '<div class="hero"><div class="hero-kicker">Dashboard Analisis Penjualan Video Game</div>'
        '<div class="hero-title">Game Sales Analytics</div><p class="hero-copy">Dashboard analisis penjualan video game.</p></div>',
        unsafe_allow_html=True,
    )
    st.warning("Tidak ada data untuk kombinasi filter tersebut. Silakan ubah filter di sidebar.")
    st.stop()

year_data = filtered.dropna(subset=["Year"]).copy()
year_data["Year"] = year_data["Year"].astype(int)

# ------------------------------ HEADER -------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-kicker">Game market intelligence · dashboard interaktif</div>
        <div class="hero-title">Video Game Sales Analytics</div>
        <p class="hero-copy">Dashboard interaktif untuk eksplorasi dataset penjualan video game global (1980–2020).</p>
        <span class="hero-tag">🎮 DATASET 1980–2020 &nbsp; • &nbsp; GLOBAL SALES &nbsp; • &nbsp; INTERACTIVE EXPLORATION</span>
    </div>
    """,
    unsafe_allow_html=True,
)

safe_identity = {
    "name": html.escape(creator_name or "Belum diisi"),
    "nim": html.escape(creator_nim or "Belum diisi"),
    "class": html.escape(creator_class or "Belum diisi"),
    "program": html.escape(creator_program or "Belum diisi"),
    "course": html.escape(creator_course or "Belum diisi"),
    "campus": html.escape(creator_campus or "Belum diisi"),
}
st.markdown(
    f"""
    <div class="identity-card">
        <div class="section-kicker">Dashboard owner / identitas akademik</div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(155px,1fr));gap:8px 22px;margin-top:12px;">
            <div><div class="identity-label">Nama</div><div class="identity-value">{safe_identity['name']}</div></div>
            <div><div class="identity-label">NIM</div><div class="identity-value">{safe_identity['nim']}</div></div>
            <div><div class="identity-label">Kelas</div><div class="identity-value">{safe_identity['class']}</div></div>
            <div><div class="identity-label">Program Studi</div><div class="identity-value">{safe_identity['program']}</div></div>
            <div><div class="identity-label">Mata Kuliah</div><div class="identity-value">{safe_identity['course']}</div></div>
            <div><div class="identity-label">Perguruan Tinggi</div><div class="identity-value">{safe_identity['campus']}</div></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Tentang Dataset", expanded=True):
    st.write(
        "Dataset Video Game Sales berisi catatan penjualan video game menurut "
        "judul, platform, tahun rilis, genre, publisher, dan wilayah penjualan. "
        "Variabel penjualan meliputi Amerika Utara, Eropa, Jepang, wilayah lainnya, "
        "serta total penjualan global. Data penjualan dinyatakan dalam juta unit."
    )
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Jumlah baris", f"{len(df):,}")
    d2.metric("Jumlah kolom", f"{df.shape[1]}")
    d3.metric("Rentang tahun", f"{int(df['Year'].min())}–{int(df['Year'].max())}")
    d4.metric("Jumlah genre", f"{df['Genre'].nunique()}")
    st.caption(
        f"Pemeriksaan data awal: {missing_info['year_missing']} nilai tahun kosong dan "
        f"{missing_info['publisher_missing']} nilai publisher kosong. "
        "Tahun kosong dibiarkan sebagai data tidak diketahui; publisher kosong diberi label 'Tidak diketahui'."
    )

st.markdown(
    '<div class="source-note">Sumber dataset: <a href="https://www.kaggle.com/datasets/gregorut/videogamesales" target="_blank" style="color:#66c0f4;">Kaggle – Video Game Sales</a>. '
    'Satuan penjualan pada grafik: juta unit, kecuali grafik proporsi wilayah yang juga menampilkan persentase.</div>',
    unsafe_allow_html=True,
)

# -------------------------------- KPI ---------------------------------------
total_sales = filtered["Global_Sales"].sum()
n_games = filtered["Name"].nunique()
n_platforms = filtered["Platform"].nunique()
top_game = filtered.loc[filtered["Global_Sales"].idxmax()]

st.markdown('<div class="section-kicker">Market overview</div>', unsafe_allow_html=True)
st.subheader("Ringkasan Performa Penjualan")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total penjualan global", f"{total_sales:,.2f} juta", help="Akumulasi Global_Sales sesuai filter aktif.")
c2.metric("Jumlah judul game", f"{n_games:,}")
c3.metric("Jumlah platform", f"{n_platforms}")
c4.metric(
    "Game dengan penjualan tertinggi",
    str(top_game["Name"]),
    f"{top_game['Global_Sales']:.2f} juta unit",
)

st.divider()
st.markdown('<div class="section-kicker">Sales intelligence</div>', unsafe_allow_html=True)
st.header("Eksplorasi Visualisasi")
st.caption("Gunakan filter pada sidebar untuk melihat bagaimana pola penjualan berubah menurut tahun, genre, dan platform.")

# -------------------------------- GRAFIK 1 ---------------------------------
st.subheader("1. Tren Penjualan Global Berdasarkan Tahun")
annual = year_data.groupby("Year", as_index=False)["Global_Sales"].sum().sort_values("Year")
fig1 = px.line(
    annual,
    x="Year",
    y="Global_Sales",
    markers=True,
    labels={"Year": "Tahun rilis", "Global_Sales": "Penjualan global (juta unit)"},
    title="Total Penjualan Global per Tahun",
)
fig1.update_traces(line=dict(color=STEAM_BLUE, width=3), marker=dict(size=7, color="#c7eaff"))
fig1.update_layout(hovermode="x unified")
style_chart(fig1, height=410)
st.plotly_chart(fig1, use_container_width=True)
with st.expander("Interpretasi grafik 1 – Tren tahunan"):
    if not annual.empty:
        peak = annual.loc[annual["Global_Sales"].idxmax()]
        lowest = annual.loc[annual["Global_Sales"].idxmin()]
        st.write(
            f"Grafik garis ini bertujuan menunjukkan perubahan total penjualan global dari tahun ke tahun. "
            f"Variabel yang digunakan adalah tahun rilis pada sumbu horizontal dan total penjualan global "
            f"pada sumbu vertikal, dengan satuan juta unit. Grafik garis dipilih karena data memiliki urutan "
            f"waktu sehingga kenaikan, penurunan, dan puncak penjualan lebih mudah diamati. Pada filter aktif, "
            f"penjualan tertinggi tercatat pada tahun {int(peak['Year'])}, yaitu {peak['Global_Sales']:.2f} juta unit, "
            f"sedangkan nilai terendah terjadi pada tahun {int(lowest['Year'])}, sebesar {lowest['Global_Sales']:.2f} juta unit. "
            f"Perbedaan antar-tahun menunjukkan bahwa penjualan tidak selalu meningkat secara konsisten. "
            f"Fluktuasi dapat berkaitan dengan perubahan generasi konsol, jumlah game yang dirilis, dan kondisi pasar. "
            f"Penerbit sebaiknya membaca tren ini bersama konteks industri dan kelengkapan data, bukan menganggap "
            f"kenaikan pada satu tahun sebagai pertumbuhan permanen."
        )
    else:
        st.write("Tidak ada data tahun yang tersedia pada filter ini sehingga tren tahunan belum dapat ditampilkan.")

# -------------------------------- GRAFIK 2 ---------------------------------
st.subheader("2. Penjualan Berdasarkan Genre")
genre_sales = (
    filtered.groupby("Genre", as_index=False)["Global_Sales"]
    .sum()
    .sort_values("Global_Sales", ascending=False)
)
fig2 = px.bar(
    genre_sales,
    x="Genre",
    y="Global_Sales",
    color="Genre",
    color_discrete_sequence=BLUE_PALETTE,
    labels={"Genre": "Genre game", "Global_Sales": "Penjualan global (juta unit)"},
    title="Total Penjualan Global Menurut Genre",
)
fig2.update_traces(marker_line_color="rgba(220,240,255,.24)", marker_line_width=0.6)
style_chart(fig2, height=430)
st.plotly_chart(fig2, use_container_width=True)
with st.expander("Interpretasi grafik 2 – Perbandingan genre"):
    top_genre = genre_sales.iloc[0]
    low_genre = genre_sales.iloc[-1]
    st.write(
        f"Grafik batang ini bertujuan membandingkan total penjualan global pada setiap genre game. "
        f"Variabel yang digunakan adalah kategori genre pada sumbu horizontal dan akumulasi penjualan global "
        f"dalam juta unit pada sumbu vertikal. Grafik batang dipilih karena efektif membandingkan nilai antar-kategori. "
        f"Pada filter aktif, genre dengan penjualan terbesar adalah {top_genre['Genre']} sebesar "
        f"{top_genre['Global_Sales']:.2f} juta unit, sedangkan yang terendah adalah {low_genre['Genre']} "
        f"sebesar {low_genre['Global_Sales']:.2f} juta unit. Rentang tersebut memperlihatkan bahwa kontribusi "
        f"penjualan tidak terbagi secara merata antar-genre. Genre berpenjualan tinggi dapat menjadi pertimbangan "
        f"dalam perencanaan portofolio, tetapi total agregat juga dipengaruhi oleh banyaknya judul yang dirilis. "
        f"Karena itu, penerbit sebaiknya melengkapi perbandingan ini dengan rata-rata penjualan per judul sebelum "
        f"menentukan genre yang paling menguntungkan."
    )

# -------------------------------- GRAFIK 3 ---------------------------------
st.subheader("3. Platform dengan Penjualan Terbesar")
platform_sales = (
    filtered.groupby("Platform", as_index=False)["Global_Sales"]
    .sum()
    .sort_values("Global_Sales", ascending=False)
    .head(12)
)
fig3 = px.bar(
    platform_sales.sort_values("Global_Sales"),
    x="Global_Sales",
    y="Platform",
    orientation="h",
    color="Global_Sales",
    color_continuous_scale=[[0, "#17496f"], [0.55, "#1a9fff"], [1, "#9bdcff"]],
    labels={"Platform": "Platform", "Global_Sales": "Penjualan global (juta unit)"},
    title="12 Platform Teratas Berdasarkan Penjualan",
)
style_chart(fig3, height=455)
fig3.update_layout(coloraxis_colorbar=dict(title=dict(text="Juta unit", font=dict(color=PLOT_FONT)), tickfont=dict(color=PLOT_FONT)))
st.plotly_chart(fig3, use_container_width=True)
with st.expander("Interpretasi grafik 3 – Perbandingan platform"):
    top_platform = platform_sales.iloc[0]
    second_platform = platform_sales.iloc[1] if len(platform_sales) > 1 else top_platform
    st.write(
        f"Grafik batang horizontal ini bertujuan membandingkan platform berdasarkan total penjualan global. "
        f"Variabel yang digunakan adalah nama platform pada sumbu vertikal dan total Global_Sales pada sumbu "
        f"horizontal, dengan satuan juta unit. Grafik horizontal dipilih agar nama platform mudah dibaca dan "
        f"perbedaan panjang batang terlihat jelas. Dua platform teratas pada filter aktif adalah {top_platform['Platform']} "
        f"dengan {top_platform['Global_Sales']:.2f} juta unit dan {second_platform['Platform']} dengan "
        f"{second_platform['Global_Sales']:.2f} juta unit. Perbandingan ini menunjukkan adanya perbedaan kontribusi "
        f"penjualan antarplatform. Hal tersebut dapat dipengaruhi oleh basis pengguna, masa edar perangkat, dan "
        f"ketersediaan katalog game. Karena nilai merupakan akumulasi historis, hasil ini tidak boleh langsung "
        f"diartikan sebagai tingkat popularitas platform pada masa sekarang."
    )

# -------------------------------- GRAFIK 4 ---------------------------------
st.subheader("4. Kontribusi Penjualan per Wilayah")
region_cols = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]
region_names = {
    "NA_Sales": "Amerika Utara",
    "EU_Sales": "Eropa",
    "JP_Sales": "Jepang",
    "Other_Sales": "Wilayah lainnya",
}
region = (
    filtered[region_cols]
    .sum()
    .rename(index=region_names)
    .rename_axis("Wilayah")
    .reset_index(name="Penjualan")
)
region["Persentase"] = region["Penjualan"] / region["Penjualan"].sum() * 100
fig4 = px.pie(
    region,
    names="Wilayah",
    values="Penjualan",
    hole=0.48,
    color="Wilayah",
    color_discrete_sequence=["#1a9fff", "#66c0f4", "#27658e", "#9bdcff"],
    title="Proporsi Penjualan Berdasarkan Wilayah",
)
fig4.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(line=dict(color="#102033", width=2)),
    hovertemplate="%{label}: %{value:.2f} juta unit<br>Proporsi: %{percent}<extra></extra>",
)
style_chart(fig4, height=430)
st.plotly_chart(fig4, use_container_width=True)
with st.expander("Interpretasi grafik 4 – Komposisi wilayah"):
    largest_region = region.loc[region["Penjualan"].idxmax()]
    smallest_region = region.loc[region["Penjualan"].idxmin()]
    st.write(
        f"Diagram donat ini bertujuan menunjukkan komposisi penjualan dari empat wilayah, yaitu Amerika Utara, "
        f"Eropa, Jepang, dan wilayah lainnya. Variabel yang digunakan adalah wilayah geografis dan total penjualan "
        f"regional dalam juta unit; persentase pada irisan menunjukkan bagian setiap wilayah dari keseluruhan. "
        f"Diagram donat dipilih karena memudahkan pembaca melihat kontribusi relatif tiap wilayah. Pada filter aktif, "
        f"kontributor terbesar adalah {largest_region['Wilayah']} dengan {largest_region['Penjualan']:.2f} juta unit "
        f"({largest_region['Persentase']:.2f}%), sedangkan yang terkecil adalah {smallest_region['Wilayah']} "
        f"dengan {smallest_region['Penjualan']:.2f} juta unit ({smallest_region['Persentase']:.2f}%). "
        f"Perbedaan proporsi mengindikasikan distribusi pasar yang tidak seragam. Penerbit dapat menggunakan temuan "
        f"ini sebagai pertimbangan awal untuk strategi pemasaran dan lokalisasi, tetapi perlu data tambahan sebelum "
        f"menyimpulkan penyebab perbedaan perilaku konsumen antarwilayah."
    )

# -------------------------------- GRAFIK 5 ---------------------------------
st.subheader("5. Hubungan Jumlah Judul dan Penjualan per Genre")
genre_count = filtered.groupby("Genre", as_index=False).agg(
    Jumlah_Game=("Name", "nunique"),
    Penjualan_Global=("Global_Sales", "sum"),
)
genre_count["Rata_rata_per_judul"] = genre_count["Penjualan_Global"] / genre_count["Jumlah_Game"]
fig5 = px.scatter(
    genre_count,
    x="Jumlah_Game",
    y="Penjualan_Global",
    size="Penjualan_Global",
    color="Genre",
    color_discrete_sequence=BLUE_PALETTE,
    hover_name="Genre",
    hover_data={"Rata_rata_per_judul": ":.2f"},
    labels={
        "Jumlah_Game": "Jumlah judul game",
        "Penjualan_Global": "Penjualan global (juta unit)",
        "Rata_rata_per_judul": "Rata-rata penjualan per judul (juta unit)",
    },
    title="Jumlah Judul Game vs Total Penjualan Menurut Genre",
)
fig5.update_traces(marker=dict(line=dict(color="rgba(220,240,255,.35)", width=1), opacity=.88))
style_chart(fig5, height=440)
st.plotly_chart(fig5, use_container_width=True)
with st.expander("Interpretasi grafik 5 – Hubungan jumlah judul dan penjualan"):
    correlation = genre_count["Jumlah_Game"].corr(genre_count["Penjualan_Global"])
    largest_count = genre_count.loc[genre_count["Jumlah_Game"].idxmax()]
    highest_average = genre_count.loc[genre_count["Rata_rata_per_judul"].idxmax()]
    if pd.isna(correlation):
        corr_text = "Korelasi tidak dapat dihitung karena variasi data tidak mencukupi."
    else:
        corr_text = f"Koefisien korelasi Pearson antara jumlah judul dan total penjualan adalah {correlation:.2f}."
    st.write(
        f"Scatter plot ini bertujuan melihat hubungan antara jumlah judul game dan total penjualan global pada "
        f"setiap genre. Variabel yang digunakan adalah jumlah judul unik pada sumbu horizontal dan akumulasi "
        f"Global_Sales pada sumbu vertikal; ukuran titik juga menggambarkan besarnya penjualan. Scatter plot dipilih "
        f"karena dapat memperlihatkan pola hubungan dua variabel numerik sekaligus menandai genre yang menonjol. "
        f"Genre dengan jumlah judul terbanyak adalah {largest_count['Genre']} ({int(largest_count['Jumlah_Game'])} judul), "
        f"sementara rata-rata penjualan per judul tertinggi terdapat pada genre {highest_average['Genre']} "
        f"({highest_average['Rata_rata_per_judul']:.2f} juta unit per judul). {corr_text} Temuan ini perlu dibaca hati-hati: "
        f"korelasi pada tingkat genre tidak membuktikan bahwa penambahan judul menyebabkan penjualan meningkat. "
        f"Penerbit sebaiknya menilai jumlah rilis bersama rata-rata penjualan per judul agar genre dengan banyak "
        f"rilis tidak otomatis dianggap paling efisien."
    )

# ------------------------ RINGKASAN DAN KESIMPULAN -------------------------
st.divider()
st.markdown('<div class="section-kicker">Data explorer</div>', unsafe_allow_html=True)
st.subheader("Ringkasan Data Game")
st.dataframe(
    filtered[
        [
            "Rank", "Name", "Platform", "Year", "Genre", "Publisher",
            "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales",
        ]
    ].sort_values("Global_Sales", ascending=False),
    use_container_width=True,
    hide_index=True,
)

st.markdown('<div class="section-kicker">Key findings</div>', unsafe_allow_html=True)
st.subheader("Kesimpulan dan Rekomendasi")
region_top = region.loc[region["Penjualan"].idxmax()]
st.markdown(
    f"""
- Pada filter aktif, total penjualan global mencapai **{total_sales:,.2f} juta unit** dari **{n_games:,} judul game**.
- Genre dengan penjualan agregat terbesar adalah **{genre_sales.iloc[0]['Genre']}** dengan **{genre_sales.iloc[0]['Global_Sales']:.2f} juta unit**.
- Platform dengan penjualan agregat terbesar adalah **{platform_sales.iloc[0]['Platform']}** dengan **{platform_sales.iloc[0]['Global_Sales']:.2f} juta unit**.
- Wilayah dengan kontribusi penjualan terbesar adalah **{region_top['Wilayah']}** sebesar **{region_top['Persentase']:.2f}%**.
- Penerbit dapat mempertimbangkan genre dan wilayah dengan kontribusi besar saat menyusun strategi portofolio dan pemasaran. Namun, keputusan sebaiknya juga mempertimbangkan rata-rata penjualan per judul, periode rilis, karakteristik pasar, dan perubahan teknologi.
"""
)