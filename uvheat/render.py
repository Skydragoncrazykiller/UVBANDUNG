"""Render hasil ke Markdown (README), HTML (GitHub Pages) dan grafik PNG."""
from __future__ import annotations

import html

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .core import (HI_LEVELS, HI_TINDAKAN, LOKASI, SEGMEN, SEGMEN_ORDER, UV_LEVELS, UV_TINDAKAN, fmt_id,
                   fmt_jendela, hi_level, jendela_proteksi_uv, pesan_mahasiswa, poin_tindakan,
                   rentang_std, uv_level)

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus",
         "September", "Oktober", "November", "Desember"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def tanggal_id(ts: pd.Timestamp) -> str:
    return f"{HARI[ts.weekday()]}, {ts.day} {BULAN[ts.month - 1]} {ts.year}"


def ringkasan(df_hari: pd.DataFrame) -> dict:
    i = df_hari["uv_index"].idxmax()
    uv, jam = float(df_hari.loc[i, "uv_index"]), int(df_hari.loc[i, "jam"])
    hi = float(df_hari["heat_index"].max())
    lv = uv_level(uv)
    k = {
        "uv": uv, "uv_jam": jam, "uv_label": lv[2], "uv_bg": lv[3], "uv_fg": lv[4],
        "proteksi": fmt_jendela(jendela_proteksi_uv(df_hari)),
        "hi": hi, "hi_label": hi_level(hi)[2], "hi_bg": hi_level(hi)[3], "hi_fg": hi_level(hi)[4],
    }
    k["pesan"] = pesan_mahasiswa(uv, jam, k["proteksi"], hi)
    return k


def _uv_cell(r) -> str:
    jam = f" ({int(r.jam_uv_max):02d}:00)" if pd.notna(r.jam_uv_max) and r.uv_max >= 0.5 else ""
    return f"**{fmt_id(r.uv_max)}** {r.uv_label}{jam}" if r.uv_max >= 0.5 else r.uv_label


# --------------------------------------------------------------------- Markdown
def markdown_today(seg_df: pd.DataFrame, df_hari: pd.DataFrame, updated: pd.Timestamp) -> str:
    k = ringkasan(df_hari)
    out = [f"**{tanggal_id(df_hari['time'].iloc[0])}** · {updated:%H:%M} WIB", "",
           "| Puncak UV | Jam proteksi | Heat index maks |", "|---|---|---|",
           f"| **{fmt_id(k['uv'])}** {k['uv_label']} ({k['uv_jam']:02d}:00) | {k['proteksi']} | **{fmt_id(k['hi'])} °C** {k['hi_label']} |", "",
           "| Segmen | Jam (WIB) | UV maks | Heat index maks | Std | Tindakan |",
           "|---|---|---|---|---|---|"]
    for r in seg_df.itertuples():
        nama = f"**{r.segmen}**" + (" (berlangsung)" if r.status == "Berlangsung" else "")
        std = "<br>".join(rentang_std(r))
        tind = "".join(f"• {p}<br>" for p in poin_tindakan(r.tindakan)).removesuffix("<br>")
        out.append(f"| {nama} | {r.jam} | {_uv_cell(r)} | **{fmt_id(r.hi_max)} °C** {r.hi_label} | {std} | {tind} |")
    out += ["", "<sub>Data: Open-Meteo. Angka adalah keluaran model, bukan pengukuran sensor di ITB; "
                "lihat [METODOLOGI.md](METODOLOGI.md) untuk asumsi dan ketidakpastian.</sub>"]
    return "\n".join(out)


def markdown_hourly(df_hari: pd.DataFrame) -> str:
    d = df_hari[(df_hari["jam"] >= 5) & (df_hari["jam"] <= 18)]
    out = ["| Jam | UV | Heat index (°C) | Suhu (°C) | RH (%) | Awan (%) |", "|---:|---:|---:|---:|---:|---:|"]
    for r in d.itertuples():
        out.append(f"| {r.jam:02d}:00 | {fmt_id(r.uv_index)} | {fmt_id(r.heat_index)} | {fmt_id(r.temperature_2m)} | {r.relative_humidity_2m:.0f} | {r.cloud_cover:.0f} |")
    return "\n".join(out)


# --------------------------------------------------------------------- HTML
_CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#17212b;--mut:#5b6773;--line:#dfe3e8;--accent:#0b5cad}
@media(prefers-color-scheme:dark){:root{--bg:#0f1318;--card:#171d24;--ink:#e8ecf0;--mut:#9aa6b2;--line:#2a323b;--accent:#6fb1f0}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:1120px;margin:0 auto;padding:32px 20px 48px}
header h1{font-size:1.55rem;margin:0 0 4px;font-weight:650;letter-spacing:-.01em}
header p{margin:0;color:var(--mut)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:24px 0}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px}
.kpi .l{font-size:.78rem;text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
.kpi .v{font-size:1.9rem;font-weight:650;line-height:1.2;margin:4px 0;font-variant-numeric:tabular-nums}
.kpi .s{color:var(--mut);font-size:.86rem}
.pill{display:inline-block;white-space:nowrap;padding:1px 9px;border:1px solid rgba(0,0,0,.22);border-radius:999px;font-size:.78rem;font-weight:600;vertical-align:middle}
h2{font-size:1.05rem;margin:32px 0 10px;font-weight:650}
.tablewrap{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow-x:auto}
table{border-collapse:collapse;width:100%;min-width:860px}
th,td{padding:11px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{font-size:.76rem;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);font-weight:600}
tr:last-child td{border-bottom:0}
tr.now td:first-child{box-shadow:inset 3px 0 0 var(--accent)}
tr.past td{color:var(--mut)}
td .n{font-variant-numeric:tabular-nums;font-weight:650}
td small{color:var(--mut);font-size:.82rem}
td ul{margin:0;padding-left:18px}td li{margin:1px 0}
.stale{display:none;margin-top:6px;color:#b45309;font-size:.85rem}
.dot{border:1px solid rgba(0,0,0,.25);display:inline-block;width:.8em;height:.8em;border-radius:50%;margin-right:6px;vertical-align:-1px}
.src{margin:6px 2px 0;color:var(--mut);font-size:.8rem}
.ref table{min-width:640px}.ref td.n,.ref th:first-child{white-space:nowrap}
.charts{display:grid;gap:14px}
.charts img{width:100%;border:1px solid var(--line);border-radius:10px;background:#fff}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 18px;margin-top:14px}
summary{cursor:pointer;font-weight:600}
details ul{margin:10px 0 2px;padding-left:20px}
footer{margin-top:32px;color:var(--mut);font-size:.82rem}
footer a,details a{color:var(--accent)}
"""


def _pill(text: str, bg: str, fg: str) -> str:
    return f'<span class="pill" style="background:{bg};color:{fg}">{html.escape(text)}</span>'


def _tindakan_ul(teks) -> str:
    if not isinstance(teks, str):
        teks = " ".join(teks)
    return "<ul>" + "".join(f"<li>{html.escape(p)}</li>" for p in poin_tindakan(teks)) + "</ul>"


def _ref_tables() -> str:
    """Tabel dasar klasifikasi (UV, heat index, tanda tubuh) mengikuti infografis draf materi kelompok."""
    uv_rows = [  # (rentang, indeks kategori di UV_LEVELS, kunci tindakan, dampak menurut infografis)
        ("0–2", 0, 1, "Risiko kecil, aman beraktivitas di luar"),
        ("3–5", 1, 2, "Kulit bisa kemerahan jika terpapar lama"),
        ("6–7", 2, 3, "Kulit terbakar dalam ±30 menit"),
        ("8–10", 3, 4, "Kulit terbakar &lt;20 menit, risiko mata dan kulit meningkat"),
        ("≥ 11", 4, 4, "Kulit terbakar ±10 menit, kerusakan sangat cepat")]
    r1 = "".join(
        f"<tr><td class='n'>{rng}</td><td>{_pill(UV_LEVELS[i][2], UV_LEVELS[i][3], UV_LEVELS[i][4])}</td>"
        f"<td>{dampak}</td><td>{_tindakan_ul(UV_TINDAKAN[a])}</td></tr>" for rng, i, a, dampak in uv_rows)
    hi_rows = [
        ("&lt; 26,7 °C<br><small>&lt; 80 °F</small>", 0, "Belum ada risiko berarti."),
        ("26,7–32,1 °C<br><small>80–89 °F</small>", 1, "Kelelahan mungkin terjadi pada paparan lama dan/atau aktivitas fisik."),
        ("32,2–39,3 °C<br><small>90–102 °F</small>", 2, "Heat stroke, kram, dan kelelahan akibat panas mungkin terjadi pada paparan lama atau aktivitas fisik."),
        ("39,4–51,6 °C<br><small>103–124 °F</small>", 3, "Kram atau kelelahan akibat panas kemungkinan besar terjadi; heat stroke mungkin terjadi."),
        ("≥ 51,7 °C<br><small>≥ 125 °F</small>", 4, "Heat stroke sangat mungkin terjadi.")]
    r2 = "".join(
        f"<tr><td class='n'>{rng}</td><td>{_pill(HI_LEVELS[i][2], HI_LEVELS[i][3], HI_LEVELS[i][4])}</td>"
        f"<td>{html.escape(dampak)}</td><td>{_tindakan_ul(HI_TINDAKAN[i]) if HI_TINDAKAN[i] else '–'}</td></tr>"
        for rng, i, dampak in hi_rows)
    tubuh = [("#90ff61", "Cukup", "Urin bening, pucat, atau kuning muda", "Pertahankan kebiasaan minum"),
             ("#fcff84", "Mulai kurang", "Haus, mulut atau bibir kering, urin kuning pekat", "Segera minum, lalu cari tempat teduh"),
             ("#ff5757", "Dehidrasi", "Pusing, lemas, sakit kepala, urin gelap",
              "Berhenti beraktivitas, berteduh, minum bertahap; cari bantuan medis bila tidak membaik")]
    r3 = "".join(f"<tr><td><span class='dot' style='background:{c}'></span>{t}</td><td>{html.escape(tanda)}</td><td>{html.escape(aksi)}</td></tr>"
                 for c, t, tanda, aksi in tubuh)
    return f"""<h2>Indeks UV</h2><div class="tablewrap ref"><table><thead><tr><th>Indeks UV</th><th>Kategori</th><th>Dampak</th><th>Tindakan</th></tr></thead><tbody>{r1}</tbody></table></div>
<p class="src">Klasifikasi: WHO, WMO, UNEP, ICNIRP (2002), diikuti BMKG. Perlindungan dianjurkan mulai UV 3.</p>
<h2>Heat index</h2><div class="tablewrap ref"><table><thead><tr><th>Heat index</th><th>Kategori</th><th>Dampak bagi tubuh</th><th>Tindakan</th></tr></thead><tbody>{r2}</tbody></table></div>
<p class="src">Klasifikasi: US National Weather Service.</p>
<h2>Tanda tubuh kekurangan cairan</h2><div class="tablewrap ref"><table><thead><tr><th>Tingkat</th><th>Tanda</th><th>Yang dilakukan</th></tr></thead><tbody>{r3}</tbody></table></div>
<p class="src">Anjuran: Kemenkes RI dan BMKG.</p>"""


def html_page(seg_df: pd.DataFrame, df_hari: pd.DataFrame, updated: pd.Timestamp) -> str:
    esc, k = html.escape, ringkasan(df_hari)
    rows = []
    for r in seg_df.itertuples():
        cls = {"Berlangsung": "now", "Selesai": "past"}.get(r.status, "")
        if r.uv_max >= 0.5:
            uv = f'<span class="n">{fmt_id(r.uv_max)}</span> {_pill(r.uv_label, r.uv_bg, r.uv_fg)}'
            if pd.notna(r.jam_uv_max):
                uv += f"<br><small>puncak {int(r.jam_uv_max):02d}:00</small>"
        else:
            uv = _pill(r.uv_label, r.uv_bg, r.uv_fg)
        hi = (f'<span class="n">{fmt_id(r.hi_max)} °C</span> {_pill(r.hi_label, r.hi_bg, r.hi_fg)}'
              f"<br><small>suhu rata-rata {fmt_id(r.suhu_mean, 0)} °C, RH {r.rh_mean}%</small>")
        stat = f"<br><small>{esc(r.status)}</small>" if r.status else ""
        std = "<br>".join(esc(x) for x in rentang_std(r))
        rows.append(f"<tr class='{cls}'><td><b>{esc(r.segmen)}</b><br><small>{r.jam}</small>{stat}</td>"
                    f"<td>{uv}</td><td>{hi}</td><td class='n' style='white-space:nowrap'>{std}</td><td>{_tindakan_ul(r.tindakan)}</td></tr>")
    stamp = f"{updated:%Y-%m-%dT%H:%M}:00+07:00"
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UV dan Heat Index ITB</title><style>{_CSS}</style></head><body><div class="wrap">
<header><h1>UV dan Heat Index ITB</h1>
<p>{esc(tanggal_id(df_hari['time'].iloc[0]))} · {updated:%H:%M} WIB</p>
<p class="stale" id="stale">Data belum diperbarui sejak waktu di atas.</p></header>
<section class="kpis">
<div class="kpi"><div class="l">Puncak UV</div><div class="v">{fmt_id(k['uv'])}</div>
<div class="s">{_pill(k['uv_label'], k['uv_bg'], k['uv_fg'])} {k['uv_jam']:02d}:00</div></div>
<div class="kpi"><div class="l">Jam proteksi</div><div class="v" style="font-size:1.5rem">{esc(k['proteksi'])}</div></div>
<div class="kpi"><div class="l">Heat index maks</div><div class="v">{fmt_id(k['hi'])} °C</div><div class="s">{_pill(k['hi_label'], k['hi_bg'], k['hi_fg'])}</div></div>
</section>
<div class="tablewrap"><table><thead><tr><th>Segmen (WIB)</th><th>UV maks</th><th>Heat index maks</th><th>Std</th><th>Tindakan</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<h2>Grafik</h2><div class="charts"><img src="today.png" alt="UV, heat index, dan suhu per jam hari ini"><img src="trend.png" alt="UV dan heat index maksimum per segmen, 14 hari"></div>
{_ref_tables()}
<footer>Data: <a href="https://open-meteo.com/">Open-Meteo.com</a> (CC BY 4.0)</footer>
</div><script>(function(){{var t=new Date("{stamp}");if(Date.now()-t.getTime()>3*3600e3){{document.getElementById("stale").style.display="block"}}}})();</script></body></html>"""


# --------------------------------------------------------------------- grafik
UV_BANDS = [(0, 3, "#8fe36b"), (3, 6, "#f2f27a"), (6, 8, "#ffa874"), (8, 11, "#ff6b6b"), (11, 16, "#b36bff")]
_STYLE = {"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#8a949e",
          "axes.labelcolor": "#33404d", "xtick.color": "#33404d", "ytick.color": "#33404d"}


def plot_today(df_hari: pd.DataFrame, path: str, now: pd.Timestamp | None = None) -> None:
    with plt.rc_context(_STYLE):
        fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 6.2), sharex=True, gridspec_kw={"height_ratios": [3, 2]})
        x = df_hari["jam"] + 0.5
        for lo, hi, c in UV_BANDS:
            a1.axhspan(lo, hi, color=c, alpha=.16, lw=0)
        a1.plot(x, df_hari["uv_index"], color="#17212b", lw=2.2, label="Indeks UV")
        a1.plot(x, df_hari["uv_index_clear_sky"], color="#17212b", lw=1, ls="--", alpha=.55, label="UV bila langit cerah")
        a1.set_ylim(0, max(12, df_hari["uv_index"].max() + 1)); a1.set_ylabel("Indeks UV")
        a1.legend(loc="center right", fontsize=8, frameon=False)
        a2.plot(x, df_hari["heat_index"], color="#c2410c", lw=2, label="Heat index")
        a2.plot(x, df_hari["temperature_2m"], color="#1c5fa8", lw=1.5, label="Suhu udara")
        a2.plot(x, df_hari["apparent_temperature"], color="#2f7d4a", lw=1.2, ls=":", label="Suhu terasa (Open-Meteo)")
        a2.axhline(26.7, color="#8a949e", lw=.8, ls="--"); a2.text(23.9, 27.15, "ambang waspada 27 °C", ha="right", fontsize=7.5, color="#5b6773")
        a2.set_ylabel("°C"); a2.legend(loc="upper left", fontsize=8, ncol=3, frameon=False)
        for ax in (a1, a2):
            for a, _ in SEGMEN.values():
                ax.axvline(a, color="#8a949e", lw=.6, ls="--")
            ax.grid(alpha=.18)
            if now is not None and df_hari["time"].iloc[0].normalize() == now.normalize():
                ax.axvline(now.hour + now.minute / 60, color="#d62f2f", lw=1.4)
        ymax = a1.get_ylim()[1]
        for seg, (a, b) in SEGMEN.items():
            a1.text((a + b) / 2, ymax * .93, seg, ha="center", fontsize=9, weight="bold", color="#33404d")
        a2.set_xticks(range(0, 25, 3)); a2.set_xlim(0, 24); a2.set_xlabel("Jam (WIB)")
        a1.set_title(f"UV dan heat index per jam · {LOKASI} · {tanggal_id(df_hari['time'].iloc[0])}", fontsize=11, loc="left")
        fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def plot_trend(hourly: pd.DataFrame, path: str, days: int = 14) -> None:
    d = hourly[hourly["tanggal"] >= hourly["tanggal"].max() - pd.Timedelta(days=days - 1)]
    piv_uv = d.pivot_table(index="segmen", columns="tanggal", values="uv_index", aggfunc="max").reindex(SEGMEN_ORDER)
    piv_hi = d.pivot_table(index="segmen", columns="tanggal", values="heat_index", aggfunc="max").reindex(SEGMEN_ORDER)
    with plt.rc_context(_STYLE):
        fig, axs = plt.subplots(1, 2, figsize=(12, 3.7))
        for ax, piv, cmap, title, vmax in ((axs[0], piv_uv, "YlOrRd", "UV maksimum per segmen", 12),
                                           (axs[1], piv_hi, "YlOrBr", "Heat index maksimum per segmen (°C)", None)):
            vals = piv.values.astype(float)
            im = ax.imshow(vals, aspect="auto", cmap=cmap, vmin=0 if vmax else None, vmax=vmax)
            ax.set_yticks(range(len(piv.index)), piv.index)
            ax.set_xticks(range(len(piv.columns)), [c.strftime("%d/%m") for c in piv.columns], rotation=60, fontsize=8)
            lo, hi = np.nanmin(vals), np.nanmax(vals)
            for (i, j), v in np.ndenumerate(vals):
                if not np.isnan(v):
                    top = (v - (0 if vmax else lo)) / ((vmax or hi) - (0 if vmax else lo) or 1)
                    ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=7, color="white" if top > .6 else "black")
            ax.set_title(title, fontsize=10, loc="left"); fig.colorbar(im, ax=ax, fraction=.04)
        fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
