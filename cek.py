"""Memeriksa event.txt sebelum dikirim. Jalankan: python3 cek.py"""
import sys
from datetime import date, datetime, timedelta, timezone
GAME = ['Mobile Legends', 'Free Fire', 'PUBG Mobile', 'Call of Duty Mobile', 'Honor of Kings', 'Magic Chess: Go Go', 'Valorant', 'Blood Strike', 'Delta Force', 'Arena of Valor', 'FC Mobile']
SAINGAN = ['lapakgaming', 'algan', 'kyubi', 'yowanastore', 'unipin', 'codashop', 'vcgamers', 'itemku', 'topuza', 'takapedia', 'tukugamez', 'easly', 'joytify', 'wyqostore', 'lapakhuda']
salah, berlaku, baris = [], 0, [x.strip() for x in open('event.txt', encoding='utf-8') if x.strip()]
kini = datetime.now(timezone(timedelta(hours=7))).date()
for i, b in enumerate(baris, 1):
    k = [x.strip() for x in b.split('|')]
    if len(k) != 8:
        salah.append(f'Baris {i}: harus 8 bagian, sekarang {len(k)}'); continue
    game, judul, mulai, selesai, jenis, pasti, ket, link = k
    try:
        m = date.fromisoformat(mulai); s = date.fromisoformat(selesai) if selesai else None
    except ValueError:
        salah.append(f'Baris {i}: tanggal salah'); continue
    if game not in GAME: salah.append(f'Baris {i}: nama game salah')
    if not 0 < len(judul) <= 80: salah.append(f'Baris {i}: judul 1 sampai 80 huruf')
    if len(ket) > 220: salah.append(f'Baris {i}: keterangan {len(ket)} huruf, paling banyak 220')
    if s and s < m: salah.append(f'Baris {i}: selesai lebih awal dari mulai')
    if jenis not in ('top up', 'gratis'): salah.append(f'Baris {i}: isi top up atau gratis')
    if pasti not in ('resmi', 'perkiraan'): salah.append(f'Baris {i}: isi resmi atau perkiraan')
    if link and not link.startswith('https://'): salah.append(f'Baris {i}: link harus https')
    if any(x in link for x in SAINGAN): salah.append(f'Baris {i}: link toko saingan')
    if not s or s >= kini: berlaku += 1
if not 3 <= berlaku or len(baris) > 60: salah.append(f'Event berlaku {berlaku}, total {len(baris)} (harus 3 sampai 60)')
KATA = [x.strip() for x in open('tanya.txt', encoding='utf-8') if x.strip()]
for i, b in enumerate(KATA, 1):
    k = [x.strip() for x in b.split('|')]
    if len(k) != 3: salah.append(f'Tanya baris {i}: harus 3 bagian, sekarang {len(k)}'); continue
    if k[0] != 'Semua' and k[0] not in GAME: salah.append(f'Tanya baris {i}: isi Semua atau nama game')
    if not all(any(c.isalnum() for c in x) for x in k[1].split(',')): salah.append(f'Tanya baris {i}: kata kunci kosong')
    if not 0 < len(k[2]) <= 300: salah.append(f'Tanya baris {i}: jawaban {len(k[2])} huruf, paling banyak 300')
    if any(x in b.lower() for x in SAINGAN): salah.append(f'Tanya baris {i}: menyebut toko saingan')
if not 3 <= len(KATA) <= 100: salah.append(f'Tanya jawab {len(KATA)} baris (harus 3 sampai 100)')
print('\n'.join(salah) or f'BENAR: {berlaku} event berlaku'); sys.exit(bool(salah))
