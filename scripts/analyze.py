#!/usr/bin/env python3
import csv,json,statistics,collections,sys
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else "data/ble_scan_sanitized.csv")))
rss=[int(r["rssi_dbm"]) for r in rows if r["rssi_dbm"]]
print(json.dumps({"rows":len(rows),"unique_hashed_devices":len({r["device_hash"] for r in rows}),"rssi_mean":round(statistics.mean(rss),2),"names":dict(collections.Counter(r["name"] for r in rows)),"manufacturers":dict(collections.Counter(r["manufacturer"] for r in rows))},indent=2))
