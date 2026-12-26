# RESEARCH-1 — S1 receipt (21.11.2026)

Script `tools/s1_ingest.py` v3, sha256 `f99d7100fb49cf1af0e84dd620009791d76929819b02b64559cac4217058b532`, reviewed by Neon (two rounds, Addendum 1). Python network only to data.binance.vision / its S3 listing; CEO approval in chat «Да, запускай».

| Phase | Run id | Status | Finished (UTC) | Key result hashes |
|---|---|---|---|---|
| listing | `37991f1d` | OK | 2026-11-21T16:26:04Z | listing_T_sha256: `282c3c2a6873b213…`, listing_V_sha256: `ae623b4b087bbbf6…`, sealed_listing_sha256: `8ee70837e251201a…` |
| download | `812d2c07` | OK | 2026-11-21T18:21:05Z | T_files_sha256: `06c8b7ce68d259a4…`, T_problems_sha256: `4c932b2aeb19218c…`, V_files_sha256: `ce88a78cc06b7c4c…`, V_problems_sha256: `7717523abd097d66…`, h_problems_sha256: `7405c088a27d1937…`, h_seal_sha256: `90f4f795e7be2ac1…` |
| membership | `dec22cb6` | OK | 2026-11-21T18:23:18Z | membership_T_sha256: `f782e14e4178c671…`, membership_V_sha256: `2f5ba19a7a91dff8…` |
| coverage | `d061bec8` | OK | 2026-11-21T18:24:24Z | coverage_T_sha256: `fd56cadafcc7a593…`, coverage_V_sha256: `d1ec42e13d6339d0…` |
| bootstrap | `7e1da2e4` | OK | 2026-11-21T18:24:26Z | H_sha256: `c68916c12cd56898…`, V_sha256: `8dbc4aee46e069b0…`, index_spec_sha256: `970495e25ed36a4c…` |

**Outcome.**
- Listing: 166 USDT perpetuals with first archive month ≤ 2022-12 (delisted contracts included); 0 archives without CHECKSUM.
- Download: 31 164 archives, all sha256-verified against Binance CHECKSUM files, 0 problems (T 16 566, V 5 439, H 9 159 sealed).
- Membership T (2020-01…2023-12): 48 months; 2020-01 has 0 members (no December-2019 monthly archive), 2020-02 has 3, 2020-03 has 10; 45 months have 20. 99 distinct members. 0 unconfirmed months, 0 invalid/conflicting kline rows.
- Membership V (2024): 12 months × 20 members, 46 distinct, 0 unconfirmed.
- Coverage: funding T 493 879 events / V 174 025, 0 conflicts, 0 anomalies; strict-step schedule flags T 14, V 2 (min-interval rule, SOURCE-SPEC §3.2 — conservative, includes interval changes). Mark T 3 990 079 bars / V 1 352 736, 0 gaps, 0 non-positive opens.
- Bootstrap indices: V W=53, H W=96 (hashes in `bootstrap/INDEX-SPEC.json`).
- H: not opened. Only receipts (`holdout/H-SEAL.json`, `holdout/ACCESS.log`).

**Next:** off-machine timestamped copy of the sealed H (Google Drive, copy only) — separate reviewed step; then S2 (engine on synthetic fixtures, Hydrogen).

**Off-machine copy of sealed H (done).** `offsite/holdout-sealed-20261121T184850Z.tar` (153 825 280 bytes, 18 321 files verified against H-SEAL, sha256 `f33f6cf0d0f9956851acf55dc2d183f41c352c1c6ec04685d6bf5648eebcbe6e`) copied to off-machine cloud storage [removed in the public copy: storage path and file id]. **Google server-side creation time: 2026-11-21T19:06:50.731Z.** Downloaded back: sha256 identical. Logged in `holdout/ACCESS.log`.
