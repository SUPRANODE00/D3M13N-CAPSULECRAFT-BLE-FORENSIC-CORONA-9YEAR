#!/usr/bin/env python3
"""Sanitize BLE scan CSV: hash MAC/UUID, drop location/session/raw hex."""
import csv, hashlib, sys
def h(v): return hashlib.sha256(v.strip().upper().encode()).hexdigest()[:16] if v else ""
def main(src,dst):
 rows=list(csv.DictReader(open(src)))
 out=[{"timestamp_iso":r["timestamp_iso"],"device_hash":h(r["mac_or_uuid"]),"name":r["name"],"rssi_dbm":r["rssi_dbm"],"rssi_peak_dbm":r["rssi_peak_dbm"],"manufacturer":r["manufacturer"],"manufacturer_company_id_hex":r["manufacturer_company_id_hex"],"service_uuids":r["service_uuids_pipe_separated"],"is_connectable":r["is_connectable"],"tx_power_dbm":r["tx_power_dbm"]} for r in rows]
 with open(dst,"w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
