BULAN_ID = [
    '', 'Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni',
    'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'
]


def format_rupiah(value):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return 'Rp0'
    formatted = f"{value:,.0f}".replace(',', '.')
    return f"Rp{formatted}"


def format_date_id(value):
    if value is None:
        return '-'
    try:
        return f"{value.day} {BULAN_ID[value.month]} {value.year}"
    except Exception:
        return str(value)
