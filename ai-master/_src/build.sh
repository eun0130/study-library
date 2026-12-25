#!/bin/sh
cd /d/0.study/ai-master/_src
cat parts/*.html > body.html
python ~/.claude/skills/study-artifact/scripts/assemble.py body.html ../ai-master.html --title "AI 활용 마스터" --desc "AI 기초, LLM 맞춤 학습, 에이전트 제작·병렬 활용, 논문·특허·영상·음악 제작" --key ai-master-study-v1 --accent "#2b4fb8" "#8ea8f5"
# 그림 요약 + 내용 보완 (ai/docs/comic-design.md)
comic=/d/0.study/ai/_src/comic/master.py
if [ -f "$comic" ]; then PYTHONUTF8=1 python ~/.claude/skills/study-artifact/scripts/comickit.py ../ai-master.html "$comic"; fi
