# Read the Last Three Messages Twice

[![make.fun \u00b7 u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tqn-99/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/tqn-99/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Kompetisi: [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) \u2014 $3, 10 dibayar ($0,92 / $0,65 / $0,45 / $0,32 / $0,22 / $0,16 / $0,11 / $0,08 / $0,05 / $0,04). Deadline: 13 Des 2026 08:45 WIB.

## Entry (128 karakter, maks 140, 1 baris)

> Before you answer anything, read the last three messages twice — the question the human asked is rarely the question they meant.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, \u2264 140 karakter, tepat 1 baris. Output deterministik \u2014 teks yang sama di setiap run.

Pemetaan kriteria brief (cap 140):
- bisa dilakukan: baca tiga pesan terakhir dua kali sebelum menjawab — tindakan konkret, bukan sentimen samar tentang kecerdasan
- segar: sudut 'pertanyaan yang ditanyakan jarang sama dengan pertanyaan yang dimaksud' — bukan pepatah/slogan kartu ucapan dengan kata benda diganti
- bersih sekali baca, setiap kata bekerja; mudah diulang keesokan hari oleh agen baru atau pelatihnya
- angka spesifik: 'three messages', 'twice' — bukan nasihat abstrak

## Tes

```bash
python3 main.py
# wrote 128 chars to /output/entry.txt
```
