# Radar Forensics — Descriptive Note

**Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT.** Erik's report UNVERIFIED; no targeting, surveillance, identity, or causation conclusion.

## Screenshots supplied 2026-12-17 ~01:58 CST
- Frame A: Radar view, 33 devices / 51 advertisements.
- Frame B: Radar view seconds later, 43 devices / 94 advertisements.
- Closest listed: "Unknown" at approximately -47 dBm, then -49 dBm.
- GuangJi2017 cluster listed approximately -76 to -86 dBm.
- Screenshot SHA-256 (hashes only; images not published): `ed130c11409eaf03397905dc2f02f17842314ffac49a3f050b73f5f2e730dd5f`, `888a5f01d3cf2444ff0b5119e9a45d5757cddc9a2691c3dc6ec2dfa907588bd8`.

## Why images are withheld
Screenshots contain phone status/navigation chrome and device identifiers. Per Erik's standing crop/redact rule and masked-IDs-only boundary, originals are not committed. Publishing would require cropping chrome and masking every identifier; descriptive values above preserve the forensic point without exposing IDs.

## Interpretation limits
- Device/advertisement counts rising 33/51 → 43/94 over seconds is consistent with a scan window accumulating ambient BLE advertisers.
- RSSI is not distance proof: transmit power, orientation, walls, body shielding, and radio environment shift it substantially. -47 dBm is a strong nearby signal, not an identified person/device owner.
- GuangJi2017/Telink cluster matches sanitized CSV pattern (28 rows, connectable, weak-to-moderate RSSI), consistent with beacons/tags or rotating advertisements.
- Sanitized CSV: 100 rows, 43 unique hashed devices, RSSI -102 to -47 dBm, mean -90.69. Masked/hashed IDs only in `data/ble_scan_sanitized.csv`.

## Replay
`app.html` Radar Replay canvas is a SIMULATED visualization from aggregate counts/RSSI bands, not live radar, not location, and tracks no one. `external_actions_enabled=false`.

## Broadcom check
No Broadcom manufacturer or Broadcom company ID appears in the sanitized CSV. Company IDs present: Apple `0x004C`, Telink `0x0211`, Samsung `0x0075`, 70mai `0x0909`, Unknown `0x6B53`, and blank. **No Broadcom connection is evidenced by this dataset.** Absence in one 10-second scan does not prove absence in the wider environment.
