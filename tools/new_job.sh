#!/usr/bin/env bash
# 사용법: bash tools/new_job.sh MMDD <포스터 이미지> [jesus|female|male] [아바타 이미지(선택)]
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"
D="$1"; POSTER="$2"; G="${3:-jesus}"; AV="$4"
J="$KIT/jobs/bt_$D"; mkdir -p "$J/tts"
cp "$KIT"/tools/{tpl.html,timeline.py,build.py,snap.py,render.py,mix.py,prep.py,verify.py,make_lines.py,render_all.sh,trim.sh} "$J/"
cp -r "$KIT/assets/fonts" "$J/"; cp "$KIT/assets/bgm1.mp3" "$J/bgm1.mp3"
cp "$KIT/examples/config_example.json" "$J/config.json"; cp "$KIT/examples/script_example.json" "$J/script.json"
cp "$POSTER" "$J/meal.png"
if [ -n "$AV" ]; then cp "$AV" "$J/avatar.png"; else cp "$KIT/assets/avatar_${G}_cut.png" "$J/avatar_cut.png"; fi
if [ "$G" != "male" ]; then F="$KIT/assets/tts_fixed_eunji"
  cp $F/intro_0.mp3 "$J/tts/00_00.mp3"; cp $F/intro_1.mp3 "$J/tts/00_01.mp3"; cp $F/menu_1.mp3 "$J/tts/01_01.mp3"
  cp $F/thanks_big.mp3 "$J/tts/02_02.mp3"; cp $F/thanks_last.mp3 "$J/tts/02_03.mp3"; cp $F/outro.mp3 "$J/tts/03_00.mp3"
  cp $F/verse_0.mp3 "$J/tts/04_00.mp3"; cp $F/verse_1.mp3 "$J/tts/04_01.mp3"; cp $F/verse_2.mp3 "$J/tts/04_02.mp3"; cp $F/bless.mp3 "$J/tts/05_00.mp3"
fi
echo "작업 폴더: $J"
