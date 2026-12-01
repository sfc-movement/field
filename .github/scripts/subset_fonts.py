"""영역운동 홈페이지 글꼴 경량화.
원본(.github/fonts-src)에서 KS X 1001 한글 2,350자 + 영문·숫자·문장부호 + 사이트에 실제로 쓰인 글자만 남겨 assets/fonts 에 저장한다.
새 글을 올렸는데 드문 글자가 시스템 글꼴로 보이면 이 스크립트를 다시 돌린다: python3 .github/scripts/subset_fonts.py
"""
import glob, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, ".github", "fonts-src")
OUT = os.path.join(ROOT, "assets", "fonts")
chars = set()
for b1 in range(0xB0, 0xC9):          # KS X 1001 한글 영역
    for b2 in range(0xA1, 0xFF):
        try: chars.add(bytes([b1, b2]).decode("euc-kr"))
        except UnicodeDecodeError: pass
chars |= {chr(c) for c in range(0x20, 0x7F)}
chars |= set("·‘’“”…–—―•※○●◇◆□■△▲▽▼☆★♡♥→←↑↓↗·「」『』《》〈〉【】〔〕()[]{}%°×÷±~∙ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅓㅗㅜㅡㅣㅠㅜ")
for pat in ["**/*.html", "_data/**/*.json", ".github/ISSUE_TEMPLATE/*.yml", "assets/*.js"]:
    for f in glob.glob(os.path.join(ROOT, pat), recursive=True):
        if "/.git/" in f or "2026-11-bookclub" in f: continue
        chars |= set(open(f, encoding="utf-8", errors="ignore").read())
text = "".join(sorted(c for c in chars if ord(c) >= 0x20))
tf = os.path.join(ROOT, ".github", "fonts-src", "_chars.txt")
open(tf, "w", encoding="utf-8").write(text)
for name in sorted(os.listdir(SRC)):
    if not name.endswith(".woff2"): continue
    subprocess.run(["pyftsubset", os.path.join(SRC, name), f"--text-file={tf}", "--flavor=woff2",
                    "--layout-features=*", f"--output-file={os.path.join(OUT, name)}"], check=True)
    print(name, os.path.getsize(os.path.join(OUT, name)))
os.remove(tf)
