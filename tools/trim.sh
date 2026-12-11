#!/usr/bin/env bash
# 사용법: bash trim.sh tts/raw_01_00.mp3 tts/01_00.mp3  (앞뒤 무음 제거)
ffmpeg -y -v error -i "$1" -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse" -c:a libmp3lame -q:a 2 "$2"
