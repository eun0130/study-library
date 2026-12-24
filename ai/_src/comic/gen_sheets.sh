#!/usr/bin/env bash
# 그림 장 생성: bash gen_sheets.sh math-1 math-2 …  (<이름>.prompt.txt -> D:/0.study/comic/art/<이름>.png, 동시에)
cd "$(dirname "$0")" || exit 1
one() {
  id=$(codex exec --json --skip-git-repo-check -s read-only -c model_reasoning_effort=low - < "$1.prompt.txt" 2>/dev/null \
       | grep -o '"thread_id":"[^"]*"' | head -1 | cut -d'"' -f4)
  f=$(ls -t "$HOME/.codex/generated_images/$id/"*.png 2>/dev/null | head -1)
  if [ -n "$id" ] && [ -n "$f" ]; then cp "$f" "D:/0.study/comic/art/$1.png" && echo "$1 ok"; else echo "$1 FAIL"; fi
}
for n in "$@"; do one "$n" & done
wait
