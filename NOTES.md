# Notes

## 2026-12-26 — SMART check

| Device | Model | Health | Temp | Notes |
|---|---|---|---:|---|
| /dev/sda | Samsung 870 QVO 2TB (S5VWNJ0R403665B) | PASSED | 27C | Wear 3%, 0 realloc/pending/uncorrect, 1 historical CRC error |
| /dev/sdb | Seagate ST2000DM008-2FR102 (ZFL44QSV) | PASSED | 34C | 0 realloc/pending/uncorrect, SMR, 24,821h |
| /dev/sdc | Seagate ST2000DM008-2FR102 (ZFL41R5H) | PASSED | 33C | 0 realloc/pending/uncorrect, SMR, 24,821h |
| /dev/nvme0n1 | Samsung 980 1TB (S64ANG0R553783T) | **FAILED (thermal)** | **84C** (sensor2 50C) | Critical Warning 0x02 temp threshold; no media errors; check heatsink/airflow/slot |
| /dev/nvme1n1 | Crucial CT1000P1SSD8 (202528C00CCE) | PASSED | 34C | 2% used, 27,807h, no media errors |
| /dev/nvme2n1 | Samsung 970 EVO Plus 1TB (S59ANM0R201066W) | PASSED | 44C | 0% used, no media errors |

Observation: one of the spinning rust drives (Seagate 2TB sdb/sdc) is making audible/cute little noises; SMART shows no realloc/pending/uncorrectable sectors, but keep an eye/listen for worsening and back up data.

## 2026-12-26 — Chirpy Seagate DM008 (sdb/sdc)

- Both are Seagate BarraCuda ST2000DM008-2FR102 2TB DM-SMR (FW 0001, 7200 RPM), ~24,821h, 41 cycles, SMART clean (0 realloc/pending/uncorrectable).
- APM = 128 on both (aggressive head parking). Load_Cycle_Count ~81.6k (sdb ZFL44QSV) / ~83.2k (sdc ZFL41R5H). Head_Flying_Hours only ~17h each => heads parked most of life.
- Likely cause: DM-SMR background media-cache/zone maintenance chirps (common on DM008), possibly combined with APM park/unpark clicks. Not a SMART-visible failure.
- To identify which: `sudo hdparm -Y /dev/sdb` (or sdc) and listen; or watch `Load_Cycle_Count`. If APM-related, `sudo smartctl -s apm,254 /dev/sdX` may reduce it (not a full fix for SMR maintenance noise). Watch for worsening metallic clicking/grinding or SMART pending/reallocated/uncorrectable.

## 2026-12-26 — fwupd / TPM

- `fwupdmgr get-updates`: no updatable devices (SSDs/HDDs/NVMe, Bolt receiver, 2x UEFI Device Firmware all checked, no updates available).
- No TPM present (`/dev/tpm*` absent, `fwupdmgr security`: TPM v2.0 not found). Not the cause of "no updates" — fwupd/LVFS can offer non-TPM updates; this just means no newer LVFS payload for these device/firmware versions.
- `fwupdmgr security`: HSI 0 (SMM unlocked, CPU unknown, TPM missing, Secure Boot disabled, suspend-to-ram enabled, Linux swap invalid).
