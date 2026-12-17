import csv,re,pathlib
P=pathlib.Path(__file__).parents[1]/"data/ble_scan_sanitized.csv"
rows=list(csv.DictReader(open(P)))
def test_no_raw_mac(): assert not re.search(r"([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}",P.read_text())
def test_no_dropped_cols():
 for c in ["latitude","longitude","session_id","raw_advertisement_hex","mac_or_uuid"]: assert c not in rows[0]
def test_rows(): assert len(rows)==100 and len({r["device_hash"] for r in rows})==43
def test_hash_len(): assert all(len(r["device_hash"])==16 for r in rows)
if __name__=="__main__":
 for n,f in list(globals().items()):
  if n.startswith("test_"): f();print(n,"ok")
