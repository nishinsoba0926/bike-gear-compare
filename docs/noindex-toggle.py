#!/usr/bin/env python3
"""テスト期間のnoindexを一括で付け外しする。
使い方: python3 docs/noindex-toggle.py remove   # 本公開時に全ページから外す
        python3 docs/noindex-toggle.py add      # テスト表示に戻す
        python3 docs/noindex-toggle.py status   # 現在の状態を確認
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
TAG = '<meta name="robots" content="noindex,nofollow"><!-- test-noindex -->'
def pages(): return sorted(ROOT.rglob("*.html"))
def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    changed = 0
    for p in pages():
        t = p.read_text()
        if cmd == "remove":
            t2 = re.sub(r'\n?<meta name="robots" content="noindex,nofollow">(?:<!-- test-noindex -->)?', '', t)
        elif cmd == "add":
            if 'name="robots"' in t: continue
            t2 = re.sub(r'(<meta name="viewport"[^>]*>)', r'\1\n' + TAG, t, count=1)
        elif cmd == "status":
            print(p.relative_to(ROOT), "noindex" if 'name="robots"' in t else "-")
            continue
        else:
            print(__doc__); return
        if t2 != t:
            p.write_text(t2); changed += 1
    if cmd in ("remove", "add"):
        print(f"{cmd}: {changed} pages changed")
if __name__ == "__main__":
    main()
