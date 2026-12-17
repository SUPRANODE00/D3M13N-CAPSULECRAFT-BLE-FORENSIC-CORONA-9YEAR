import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"scripts"))
from segment_pipeline import build_segment,export_segments
def main():
    s=build_segment("ATTACH","Telink/GuangJi2017","6f64462553086d8f")
    assert s["external_actions_enabled"] is False and s["side_attached_endpoint"]=="DISABLED"
    assert "segment-pipeline" in export_segments([s])
    app=(pathlib.Path(__file__).parents[1]/"app.html").read_text()
    for term in ["Intelligence Segment Pipeline","Side-Attached Endpoint","SIMULATED","Export JSON","Forensics Dashboard","Threats Dashboard"]:
        assert term in app,term
    for bad in ["fetch(","new WebSocket","geolocation"]:
        assert bad not in app,bad
    print("segment pipeline OK")
if __name__=="__main__": main()
