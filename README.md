# 🏢 콩이 비서실

근이님 전용 업무 대시보드 — **https://richcopy.github.io/kong-office/**

이맛쇼 6개 채널·꿀템저장소 발행 현황, 쿠팡 파트너스·토스쇼핑 쉐어링크 실적, 쇼다마 2027년 1월 모집 일정과 보라 추적 링크,
유튜브·애드센스 수익, 디지털 상품, 고정비·주요 일정을 한 화면에 모은 정적 페이지입니다.
아이소메트릭 '콩이 비서실' 방은 SVG로 직접 그렸고, 방을 누르면 콩이가 한마디 합니다.

## 파일

| 파일 | 역할 |
| --- | --- |
| `index.html` | 앱 본체(단일 파일, 외부 CDN·추적 스크립트 없음) |
| `apptech.html` | 🎁 앱테크·설문 수익 현황 — 상단바·바로가기에서 열림. 응모 내역·당첨 체크는 브라우저 `localStorage` 저장 |
| `naver.html` | 📝 네이버 복붙함 — 날짜별 이맛쇼 블로그·쇼다마 카페 원고(제목·본문·태그·첫 댓글) 복사 버튼과 이미지 10장 썸네일·개별/ZIP 다운로드. 원고는 파일 안 `<script id="naver-data">` JSON에 들어 있습니다 |
| `assets/naver-1203/` | 복붙함이 내려주는 원고별 이미지 10장(`blog/`, `cafe/`)과 ZIP 2개 |
| `pv/gimpo-sunlight-3d.html` | 🏠 김포 청년 매입임대 3D 일조량·입지 뷰어 — 공개용(Three.js CDN, 로그인·개인정보 없음). `?tab=hermes|acity|wellau|onepolio|lavide&season=winter|equinox|summer&time=660` 로 특정 뷰 공유 |
| `desk.html` | 💻 콩이 데스크 — PC에서 할 일을 적어 구글 시트 작업함(`Tasks`)에 넣고 콩이 답장을 보는 페이지. 상단바·바로가기에서 열림 |
| `desk-api.gs` | 콩이 데스크가 쓰는 Google Apps Script 웹앱 코드(읽기 GET·할 일 추가 POST). `desk.html` ⚙️ 연결 설정에서 붙여넣어 배포 |
| `desk.json` | 콩이 데스크의 마지막 스냅샷(실시간 연결 전 보여 주는 읽기 전용 사본, `Result` 제외) |
| `data.json` | 화면에 뿌리는 모든 수치·링크. **매일 이 파일만 갱신하면 됩니다** |
| `manifest.webmanifest` | 안드로이드 홈 화면 추가용(PWA) |
| `icons/` | 앱 아이콘(192·512·maskable·apple-touch) |
| `scripts/update_data.py` | data.json 패치 + 커밋·푸시 도구 |
| `scripts/desk_snapshot.py` | `Tasks` 탭 → `desk.json` 스냅샷(`--push` 로 반영). 5분 처리 루틴이 답장을 쓴 뒤 부르면 데스크 화면도 최신이 됩니다 |

## 매일 자동 갱신

매일 22:00 `📊 노션 콩이 업무 현황판 자동 갱신` 실행의 마지막 단계에서 이 저장소의
`data.json` 을 갱신하고 푸시합니다. 푸시 후 1분 안에 Pages에 반영됩니다.

```bash
# 오늘 발행 링크·수치 반영 예시
python3 scripts/update_data.py \
  --set schedule.1.url=https://blog.naver.com/ematshow/224499000000 \
  --set stats.published_ematshow=7 \
  --push

# 패치 파일로 한 번에
python3 scripts/update_data.py --patch /tmp/kong-patch.json --push

# 날짜가 바뀌면 루틴 상태 초기화(어제 링크 제거, 전부 '예정')
python3 scripts/update_data.py --new-day 2026-12-01 --push
```

`meta.updated_at`·`meta.updated_label`·`meta.version` 은 스크립트가 자동으로 채웁니다.
`--push` 없이 실행하면 파일만 바뀌고 원격에는 올라가지 않습니다.

`naver.html` 도 정적 페이지입니다. 다른 날짜 원고로 바꾸려면 `<script id="naver-data">` 안의
JSON(`title`·`body`·`tags`·`comment`·`images`·`zip`)만 새 원고와 이미지 경로로 바꾸고
`assets/naver-날짜/` 에 이미지를 올리면 됩니다. 페이지 코드는 그대로 씁니다.

`desk.html` 은 ⚙️ 연결 설정에 Apps Script 웹앱 URL 을 넣으면 실시간, 넣지 않으면 `desk.json` 스냅샷을 읽습니다.
스냅샷을 최신으로 만들려면 `python3 scripts/desk_snapshot.py --push`.

`apptech.html` 은 정적 페이지라서 자동 갱신되지 않습니다. 응모 내역을 늘리려면
`apptech.html` 의 `INITIAL_SURVEYS` 배열에 항목을 추가해 푸시하거나, 페이지의
`+ 수익 직접 추가` 로 브라우저에 기록합니다(기록은 그 브라우저에만 남습니다).

## 손으로 고칠 때

`data.json` 만 수정해서 `main` 에 푸시하면 됩니다. `index.html` 은 데이터가 없어도
깨지지 않게 방어적으로 짜여 있지만, 구조(키 이름)를 바꾸면 렌더 코드도 함께 봐야 합니다.

## 겨울·크리스마스 테마

`index.html` 안에 시즌 장식이 함께 들어 있습니다 — 방 안의 트리·전구줄·산타 모자·목도리·창밖 눈,
상단 겨울밤 바, 화면 전체의 눈 내림(`#snow` canvas). 인사 배지는 날짜로 계산해서 12월에는
크리스마스 D-day, 1월 초에는 새해 D-day, 3~11월에는 숨김 처리됩니다. 12월에는 콩이 첫 멘트도
크리스마스 인사로 바뀝니다. 장식을 끄려면 `#snow` canvas·`.winter-pill`·`prefers-reduced-motion`
블록만 지우면 되고, 데이터(`data.json`) 갱신과는 무관합니다.

## 구조 메모

- 발행 루틴: `schedule` (시간·채널·링크), 화요일 주간은 `weekly`
- 채널: `channels` (오늘 글 링크 + 채널 홈)
- 모집: `recruits.items` (날짜 `YYYY-MM-DD`, D-day는 브라우저에서 계산)
- 수익: `revenue.youtube` / `revenue.adsense`
- 제휴 실적: `partners.coupang`(쿠팡 파트너스) / `partners.toss`(토스쇼핑 쉐어링크) — `clicks`·`orders`·`amount`·`revenue` 누적, 최근 일별 확정은 `days`, 그 밖의 사실 한 줄은 `lines`(`d`·`n`), 정산 대기·지급 이력은 `pending`·`history`, 지표 이름은 `labels`(구매/판매, 구매금액/실결제, 수익/예상 수익)
- 고정비: `costs`, 일정: `agenda`
- 콩이 멘트: `kong_lines` (탭할 때 순환)
