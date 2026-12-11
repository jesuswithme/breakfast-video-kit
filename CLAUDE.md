# 아침잔치 감사 영상 프로젝트

새벽기도회 후 아침 식사(아침잔치)를 섬겨 주신 분들께 아바타가 감사 인사를 전하는 **유튜브용 모션그래픽 영상**을 만드는 프로젝트입니다.
사용자는 보통 **음식 포스터 이미지 1장**("오늘의 아침" 포스터)만 준다. 아바타는 키트에 기본으로 들어 있는 **예수님 아바타**(`assets/avatar_jesus_cut.png`)를 쓴다. 포스터를 받으면 질문하지 말고 한 문장으로 무엇을 만들지 말한 뒤 바로 아래 절차대로 만든다.
아바타 이미지를 함께 주면 그 이미지를 쓰고, "여성"이라고 하면 `assets/avatar_female_cut.png`, "남성"이라고 하면 `assets/avatar_male_cut.png`를 쓴다.

## 기본 요청 (사용자가 매번 쓰던 프롬프트 — 따로 말하지 않아도 항상 적용)

> 첨부한 이미지들을 분석하여 이에 맞는 영상을 모션 그래픽 디자인을 이용해서 만들어줘.
> 유튜브 영상으로 만들거니까 다이나믹하게 부탁해.
> 새벽기도회 후 아침 식사를 제공한 분에게 아바타(예수님)가 감사하는 마음을 전하고 싶어.
> 나레이션은 TopView를 이용해.
> BGM은 이 대화창에서 사용한 것을 그대로 사용해줘.
> 마지막에는 성경말씀으로 마무리해줘.
> [잠11:25] 구제를 좋아하는 자는 풍족하여질 것이요 남을 윤택하게 하는 자는 자기도 윤택하여지리라
> 최종적으로 축복하는 마음으로 맑고 활기차게 "God bless you!"라고 외친다.
> 영상 길이는 50초 내외로 해줘.

| 항목 | 기본값 | 바뀌는 경우 |
|---|---|---|
| 화면 | 1920×1080, 30fps, MP4 | — |
| 아바타 | **기본 내장 예수님 아바타** (`assets/avatar_jesus_cut.png`, 원본 `jesus.png`) — 사용자가 따로 주지 않아도 됨 | 사용자가 "여성"이라 하면 `avatar_female_cut.png`, "남성"이라 하면 `avatar_male_cut.png`, 새 아바타 이미지를 주면 그것 사용 |
| 나레이션 | TopView TTS, 여성 음성 **Eunji** (`voiceId: kKTntBsdDuheAZ0N6LTEVkDrAlQL7icT`), 부드러운 "~해요" 말투 | 남성이면 `topview_list_voices`(language `ko`)에서 남성 음성 선택, "~습니다" 말투로 전 줄 새로 생성 |
| BGM | **`assets/bgm1.mp3` (고정, 약 207초 어쿠스틱 팝)** — 다른 곡 생성·다운로드 금지 | 사용자가 다른 곡을 줄 때만 교체 |
| 말씀 | 잠언 11:25 | 사용자가 다른 말씀을 주면 verse 줄과 config.verse 교체(장·절 숫자는 한글로 읽기) |
| 마지막 외침 | "God bless you!" (화면 "God Bless / You!") | 다른 문구를 주면 script의 bless 줄과 config.bless 교체 |
| 길이 | 약 50초 (48~53초) | 요청 길이에 맞게 줄 추가·삭제 |
| 파일명 | `아침잔치_감사영상_MMDD.mp4` | — |

## 폴더 구조

```
CLAUDE.md
assets/
  bgm1.mp3                 고정 BGM
  fonts/                   Jua, Gaegu, BlackHanSans
  avatar_jesus_cut.png     기본 예수님 아바타(배경 제거 완료, 1104×1347) ← 기본값
  jesus.png                위 아바타 원본
  avatar_female_cut.png    여성 아바타(배경 제거 완료, 595×1290)
  avatar_female_original.png  여성 아바타 원본
  avatar_male_cut.png      남성 아바타(배경 제거 완료, 508×1207)
  tts_fixed_eunji/         매번 같은 문장 → 재사용(크레딧 절약, 받아쓰기 검증 완료)
tools/                     템플릿·스크립트 (new_job.sh가 작업 폴더로 복사)
examples/                  config / script 예시(11/26 실제 값)
jobs/bt_MMDD/              영상별 작업 폴더
```

## 장면 구성 (tpl.html, 고정)

1. **intro**: 새벽 하늘 → 해 돋음·교회 실루엣, "새벽기도 후의 아침" → 포스터가 폴라로이드로 날아 들어옴
2. **menu**: 포스터 줌인, 나레이션이 반찬 이름을 말하는 순간마다 카메라가 반찬으로 이동 + 번호 스티커 → 전체 보기 → 포스터 속 이름표 줌인
3. **thanks**: 하트 와이프, 아바타 등장, 이름 카드가 나레이션에 맞춰 채워짐, "정말 감사합니다!" 하트 폭발
4. **outro**: "덕분에 오늘 하루도 든든해요!" + 포스터 미니 폴라로이드
5. **verse**: 금빛 배경, "📖 잠언 11:25" 배지, 말씀이 한 글자씩(핵심 단어 빨강). 이 장면 말씀 줄은 자막 숨김
6. **bless**: 하트 폭발과 함께 "God Bless / You!" (자막 숨김)

## 작업 절차

### 1. 작업 폴더 만들기
```bash
bash tools/new_job.sh MMDD <포스터 경로>                   # 기본: 내장 예수님 아바타 (포스터만 있으면 됨)
bash tools/new_job.sh MMDD <포스터 경로> female            # 내장 여성 아바타
bash tools/new_job.sh MMDD <포스터 경로> male              # 내장 남성 아바타
bash tools/new_job.sh MMDD <포스터 경로> female <아바타 경로>  # 새 아바타 이미지를 줬을 때
cd jobs/bt_MMDD && python3 prep.py                         # IMG(포스터 크기), AVATAR 크기 출력
```
- 필요 패키지: `playwright`(Chromium), `ffmpeg`, `numpy`, `Pillow`, `faster-whisper`, 새 아바타일 때만 `rembg[cpu]`.
- 새 아바타면 `config.json`의 `avatar`를 출력된 크기로 바꾼다.

### 2. 포스터 읽기
- 날짜·요일, 섬긴 가정 이름(①줄), ②줄(보통 "봉사부") 유무, 반찬 4개(밥 제외), 국, 이름표 위치.
- 포스터에 메뉴 이름이 없으면 사진을 보고 정하고, **확실하지 않은 메뉴 이름은 보고 때 꼭 확인 요청**한다.
- 이름 뒤 A/B 같은 구분자: 나레이션에서는 빼고("박민지 님"), 화면·자막에는 그대로("박민지A") → config `disp`로 처리.

### 3. script.json (줄 수와 순서 유지 — 템플릿이 줄 번호로 동기화)
```json
[
 {"id":"intro","lines":["새벽기도 후의 아침,","오늘도 따뜻한 한 끼가 기다리고 있었어요."]},
 {"id":"menu","lines":["<수식어> <반찬1>, <반찬2>, <수식어> <반찬3>, 그리고 <수식어> <국>까지!","한 그릇 한 그릇에 사랑이 가득 담겼어요."]},
 {"id":"thanks","lines":["오늘 아침잔치를 섬겨 주신 <이름1> 님, <이름2> 님,","그리고 봉사부 여러분,","정말 감사합니다!","새벽을 깨운 그 섬김을 오래 기억할게요."]},
 {"id":"outro","lines":["덕분에 오늘 하루도 든든해요!"]},
 {"id":"verse","lines":["잠언 십일 장 이십오 절 말씀입니다.","구제를 좋아하는 자는 풍족하여질 것이요,","남을 윤택하게 하는 자는 자기도 윤택하여지리라."]},
 {"id":"bless","lines":["God bless you!"]}
]
```
- **②줄(봉사부)이 없을 때**: thanks = `["오늘 아침잔치를 섬겨 주신","<이름1> 님, <이름2> 님,","정말 감사합니다!","새벽을 깨운 그 섬김을 오래 기억할게요."]`, config `row2: null`, `nameT: [1, 0, <둘째 이름 시작초>]`.
- 이름이 1명이면 `"... 섬겨 주신 <이름> 님,"`, config `names`에 1개, `nameT: [0, t, t]`.
- 반찬 이름 순서 = 카메라 이동 순서.

### 4. 나레이션 (TopView)
- **새로 만드는 줄은 보통 2개뿐**: `01_00`(메뉴 줄), `02_00`(이름 줄). 나머지는 `new_job.sh`가 `assets/tts_fixed_eunji/`에서 복사해 둔다.
  - ②줄 있음: `tts_fixed_eunji/thanks_row2_bongsabu.mp3` → `tts/02_01.mp3`로 복사.
  - ②줄 없음: `thanks_head_only.mp3`("오늘 아침잔치를 섬겨 주신") → `tts/02_00.mp3`, 이름 줄을 새로 만들어 `tts/02_01.mp3`.
- 생성: `topview_generate_voice` (voiceId Eunji, 메뉴 줄은 `emotionName: "happy"`) → `topview_query_task`(taskType `text_to_speech`)로 `demoAudioUrl`이 나올 때까지 확인 → `curl -sSL -o tts/raw_SS_LL.mp3 <url>` → `bash trim.sh tts/raw_SS_LL.mp3 tts/SS_LL.mp3`.
- 비용: 한 줄 약 0.1크레딧.
- 실패("submit fail", "active task limit", "Request too frequent")면 그 줄만 다시 제출한다. **실패한 자리를 다른 파일로 채우지 않는다** (예전에 같은 음성이 두 번 나온 사고 원인).
- **모든 새 클립은 `python3 verify.py 01_00 02_00`으로 받아쓰기 확인**한다. 문장이 맞는지 보고, 단어 시작 시각으로:
  - `dt` = [반찬1, 반찬2, 반찬3, 국 이름 시작초] (menu 첫 줄 기준, 수식어 말고 반찬 이름 시작)
  - `nameT` = [이름이 있는 thanks 줄 번호, 첫 이름 시작초, 둘째 이름 시작초]
  - 받아쓰기가 이름을 비슷하게(해/혜 등) 쓰는 건 정상. 완전히 다르면 다시 생성.
- TopView 도구가 보이지 않으면(연결 끊김): 나머지를 모두 준비해 두고, 사용자에게 TopView 커넥터를 다시 연결해 달라고 한 뒤 기다린다. 다른 TTS로 임의 대체하지 않는다.

### 5. config.json (examples/config_example.json 참고)
- `img`: 포스터 크기, `avatar`: 아바타 크기
- `kick`: `"☀ 11.26 THU · 새벽기도 후 아침잔치"` (요일 영문 MON~SUN), `ban`: `"11/26(목) 아침잔치 섬긴 가정"`
- `names`, `row2`("봉사부 여러분" 또는 null), `row2Line`: 1, `bigIdx`: 2
- `dishes`: 4개, 각 `{"n":이름,"em":이모지,"p":[포스터 원본 픽셀 x,y],"d":[스티커 오프셋 보통 -200~-600, -300~-360],"cam":[화면X,화면Y,줌 1.9]}`
- `dt`, `nameT`: 4단계 값, `nameCard`: 포스터 속 이름표 중심(원본 픽셀)
- `outro`: `"덕분에 오늘 하루도<br>든든해요!"`, `bless`: `["God Bless","You!"]`
- `disp`: `[["이철수 님, 최수진 님","이철수B 님, 최수진A 님"],["잠언 십일 장 이십오 절","잠언 11장 25절"]]`
- `verse.foot`: 날짜·이름 맞춰 수정
- 세로형 포스터도 그대로 동작한다(전체 보기에서 양옆은 블러 배경).

### 6. 타임라인 · 점검
```bash
python3 make_lines.py && python3 timeline.py && python3 build.py   # TOTAL ≈ 50초 확인
python3 snap.py 5.5 8.6 9.9 11.2 13.4 15.6 18.0 23.5 26.5 32      # grid.jpg 확인
```
- 찍을 순간: 포스터 카드 등장, 반찬 4개 줌(각 반찬 시작+0.7초), 전체 보기, 이름표 줌, 이름 카드 채워진 뒤, "정말 감사합니다!", outro.
- 체크: 스티커가 반찬을 가리거나 화면 밖인지, 카메라가 반찬을 벗어났는지, 이름·날짜 오타, 콘솔 에러.

### 7. 렌더 · 전달
```bash
bash render_all.sh MMDD     # 3분할 병렬 렌더 → mix.m4a(BGM 더킹·loudnorm) → 합치기 → check.jpg
```
- `check.jpg`(12프레임)를 직접 보고 확인한 뒤 결과 MP4를 사용자에게 보낸다.
- `pgrep -f` / `pkill -f`는 쓰지 않는다.

## 보고 (한국어, 짧게)
- 파일명·길이, 장면 흐름 4줄(반찬 순서, 이름 카드 내용, 말씀, 마지막 외침)
- 나레이션: TopView Eunji, 새로 만든 줄 수와 크레딧, 받아쓰기 확인 여부
- BGM: 고정 곡 사용
- **확인 필요**: 사진만 보고 붙인 메뉴 이름, 이름 읽기(A/B 생략). 고칠 때는 해당 줄만 TTS 재생성 → make_lines/timeline/build → 재렌더.

## 지난 피드백 (반복 금지)
- 같은 음성이 두 번 나오면 안 된다 → 클립마다 받아쓰기 확인.
- 국 이름을 사용자가 정정한 적 있다("고추장찌개") → 메뉴 이름이 불확실하면 반드시 확인 요청.
