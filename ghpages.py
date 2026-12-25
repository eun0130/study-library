"""GitHub Pages 용 gh-pages 브랜치를 만든다.

main 브랜치의 파일을 그대로 쓰되, HTML 안의 Claude 아티팩트 링크(claude.ai/artifact/…)를
저장소 안 상대 경로로 바꾼다. 회사 망처럼 claude.ai 가 막힌 곳에서도 책끼리 이어지게 한다.
원본(main)과 아티팩트용 파일은 바꾸지 않는다.

  python ghpages.py          # 만들고 push
  python ghpages.py --dry    # 만들기만 하고 남은 외부 링크 보고
  python ghpages.py --only ai-daily index.html   # 이 폴더·파일만 갱신(나머지는 그대로 둔다)
"""
import os, posixpath, re, shutil, subprocess, sys, tempfile

DAYS = "ai-daily/days"  # 수업 자료는 새벽 자동 올리기가 gh-pages 에 직접 넣는다. 그쪽이 최신이라 main 의 사본으로 덮지 않는다
ROOT = os.path.dirname(os.path.abspath(__file__))
# 아티팩트 id 앞 6글자 → 저장소 안 경로
MAP = {
    "RwJ8BK": "ai/index.html",            # AI 완전 정복 학습서
    "2i6S1p": "ai-master/ai-master.html", # AI 활용 마스터
    "VKFhKX": "splunk/splunk.html",       # Splunk 완전 정복
    "XWpk7K": "ai-dlc/ai-dlc.html",       # AI-DLC 완전 정복
    "KniG9s": "ai-native-kpi/trace-kpi.html",  # AI-Native 추적성과 KPI
    "N2Rims": "cuda/index.html",          # CUDA 프로그래밍 완전 정복
    "G8umow": "invest/index.html",        # 주식·부동산 스터디
    "Kko2cr": "ai-daily/index.html",      # AI 하루 수업
    "N81iUU": "index.html",               # 아티팩트 서재 → 사이트 첫 화면
}
LINK = re.compile(r'https://claude\.ai/artifact/([A-Za-z0-9]+)(/[A-Za-z0-9_./-]+\.html)?(#[^"\'\s<>]*)?')


def git(*a, cwd=ROOT):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout


def rewrite(doc, page):
    """page: 사이트 루트 기준 경로(예: ai/llm.html). 바꾼 문서와 못 바꾼 링크 목록."""
    here = posixpath.dirname(page) or "."
    left = []

    def sub(m):
        target = MAP.get(m.group(1)[:6])
        if not target:
            left.append(m.group(0))
            return m.group(0)
        if m.group(2):  # 묶음 안 파일을 직접 가리킨 링크
            target = posixpath.join(posixpath.dirname(target), m.group(2).lstrip("/"))
        rel = posixpath.relpath(target, here)
        return rel + (m.group(3) or "")

    return LINK.sub(sub, doc), left


def build(out, only=()):
    files = [f for f in git("ls-files").splitlines() if f != "ghpages.py" and not f.startswith(".github/")]
    if os.path.exists(os.path.join(out, DAYS, "index.json")):
        files = [f for f in files if not f.startswith(DAYS + "/")]
    if only:
        files = [f for f in files if f == ".gitignore" or any(f == o or f.startswith(o + "/") for o in only)]
        if files == [".gitignore"]:
            sys.exit("--only 에 맞는 파일이 없음 (git add 했는지 확인)")
    left_all = {}
    for f in files:
        src = os.path.join(ROOT, f)
        dst = os.path.join(out, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if f.endswith(".html") and "/_src/" not in "/" + f and "-src/" not in f:
            with open(src, encoding="utf-8", newline="") as fh:
                doc = fh.read()
            doc, left = rewrite(doc, f)
            if left:
                left_all[f] = sorted(set(left))
            with open(dst, "w", encoding="utf-8", newline="") as fh:
                fh.write(doc)
        else:
            shutil.copyfile(src, dst)
    open(os.path.join(out, ".nojekyll"), "w").close()
    return len(files), left_all


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    dry = "--dry" in sys.argv
    only = [a.strip("/") for a in sys.argv[sys.argv.index("--only") + 1:] if a != "--dry"] if "--only" in sys.argv else []
    if "--only" in sys.argv and not only:
        sys.exit("--only 뒤에 폴더나 파일을 적는다")
    tmp = tempfile.mkdtemp(prefix="ghpages-")
    wt = os.path.join(tmp, "site")
    have = git("ls-remote", "--heads", "origin", "gh-pages").strip()
    if have:
        git("fetch", "-q", "origin", "gh-pages")
        git("worktree", "add", "-q", "-B", "gh-pages", wt, "origin/gh-pages")
    else:
        git("worktree", "add", "-q", "--detach", wt)
        git("checkout", "-q", "--orphan", "gh-pages", cwd=wt)
    try:
        for name in [] if only else os.listdir(wt):  # 생성 브랜치 내용만 비운다 (.git 제외)
            if name == ".git":
                continue
            p = os.path.join(wt, name)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
        if have and not only and git("ls-tree", "HEAD", DAYS, cwd=wt).strip():
            git("checkout", "-q", "HEAD", "--", DAYS, cwd=wt)
        n, left = build(wt, only)
        print("files", n)
        for f, ls in left.items():
            print("LEFT", f, ls)
        if dry:
            print("dry run:", wt)
            return 0
        git("add", "-A", cwd=wt)
        if not git("status", "--porcelain", cwd=wt).strip():
            print("no change")
            return 0
        head = git("rev-parse", "--short", "HEAD").strip()
        git("-c", "user.name=eun0130", "-c", "user.email=eun0130@users.noreply.github.com",
            "commit", "-q", "-m", "gh-pages: main %s 에서 생성 (아티팩트 링크 → 내부 링크)" % head, cwd=wt)
        git("push", "-q", "origin", "gh-pages", cwd=wt)
        print("pushed gh-pages from", head)
    finally:
        if not dry:
            git("worktree", "remove", "--force", wt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
