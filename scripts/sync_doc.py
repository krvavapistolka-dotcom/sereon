# Stiahne text Google dokumentu a ulozi ho do story.json (len ked sa zmenil).
import json, os, sys, urllib.request, datetime
DOC_ID = "1-1BEZa3p3knvEvpM3Pao3UA3f71SnAV_92IV-fA55RQ"
URL = f"https://docs.google.com/document/d/{DOC_ID}/export?format=txt"
OUT = "story.json"
req = urllib.request.Request(URL, headers={"User-Agent": "sereon-sync"})
text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")
if text.lstrip().lower().startswith("<!doctype") or "<html" in text[:200].lower():
    sys.exit("Dokument nie je verejny: nastav zdielanie na 'Kazdy, kto ma odkaz, moze zobrazit'.")
text = text.replace("\r\n", "\n").strip()
old = {}
if os.path.exists(OUT):
    old = json.load(open(OUT, encoding="utf-8"))
if old.get("text") == text:
    print("Bez zmeny."); sys.exit(0)
data = {"source": "google-docs", "docId": DOC_ID,
        "updated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "text": text}
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Synchronizovane.")
