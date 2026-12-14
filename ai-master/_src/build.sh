#!/bin/sh
cd /d/0.study/ai-master/_src
cat parts/*.html > body.html
python ~/.claude/skills/study-artifact/scripts/assemble.py body.html ../ai-master.html --title "AI 활용 마스터" --desc "AI 기초, LLM 맞춤 학습, 에이전트 제작·병렬 활용, 논문·특허·영상·음악 제작" --key ai-master-study-v1 --accent "#2b4fb8" "#8ea8f5"
