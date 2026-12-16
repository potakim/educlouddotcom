# EDUCLOUD 홈페이지

에듀클라우드닷컴(주) 새 홈페이지. 2차 시안(F 뮤직룸 미니홈)을 바탕으로 만든 정적 사이트입니다. 12/16 요청으로 대문 페이지를 없애고, 대문의 도트 섬 월드 그림을 미니홈 전체 배경으로 옮겼습니다.
빌드 과정 없이 HTML/CSS/JS 파일만으로 동작합니다. 네이버클라우드 Object Storage + Global Edge 배포 방법은 [docs/deploy-ncp.md](docs/deploy-ncp.md)에 있습니다.

## 구성
| 파일 | 내용 |
|---|---|
| `index.html` | 미니홈(뮤직룸). 사이트 첫 화면. 탭: 홈 · AI 음악 · 클라우드 · News(`#news`) · Contact(`#contact`, 예전 `#guestbook` 주소도 열림) (`/#music` 처럼 바로 열 수 있음). 배경은 `assets/img/world.svg` |
| `home.html` | 예전 주소용. `home.html#music` 같은 링크를 `/#music`으로 넘겨 줌 |
| `privacy.html` | 개인정보처리방침. 문의 폼 동의 문구(자세히 보기)에서 연결 |
| `css/site.css` | 전체 스타일 |
| `js/site.js` | BGM(임시 칩튠), 탭, 사진 크게 보기, 방명록 문의 폼 |
| `server/ncp-contact/` | 문의 폼 → 메일 전송용 네이버클라우드 Cloud Functions 코드 |
| `scripts/deploy-ncp.sh` | 네이버클라우드 Object Storage 업로드 스크립트 |
| `docs/` | [문의 폼 연결](docs/contact-form.md), [네이버클라우드 배포](docs/deploy-ncp.md) 안내 |
| `assets/img/` | 도트 그림 SVG (`tools/pixelart.py`로 생성) |
| `assets/photos/` | 기존 사이트 행사 사진 31장. 12/16 사진첩 탭을 빼서 지금은 화면에 쓰지 않음 |
| `assets/partners/` | 에듀클라우드 파트너스 로고 50개. 12/16 파트너스 탭을 빼서 지금은 화면에 쓰지 않음 |
| `assets/fonts/` | 프리텐다드(본문), 갈무리11(한글 제목·탭·버튼), Press Start 2P(영문 라벨), 개구(손글씨 한 줄) — 모두 SIL OFL, 직접 호스팅 |

## 로컬에서 보기
```
python3 -m http.server 8000
# http://localhost:8000
```

## 자료가 오면 바꿀 곳 (`[대괄호]`로 표시)
- **AI 음악 샘플 곡**: 12/16 요청으로 AI 음악 탭의 JUKEBOX(샘플 듣기)를 뺐습니다. 12/16 요청으로 상단 BGM 버튼과 홈의 대표 샘플 곡(NOW PLAYING)도 숨겼습니다. `index.html`에 `[숨김 12/16]` 주석으로 남겨 두었으니 곡을 받으면 주석만 풀면 다시 보입니다. 샘플을 다시 싣게 되면 `<li data-track data-src="파일경로">` 형태로 넣으면 `js/site.js`가 재생합니다.
- **로고**: `index.html` 왼쪽 위 `EDUCLOUD` 글자(`.brand-mh`) 자리에 로고 이미지를 넣기
- **연락처**: 12/16 요청으로 푸터의 회사명·주소·사업자등록번호·이메일·저작권 줄을 뺐고, 이어서 푸터 자체를 없앰. 개인정보처리방침은 문의 폼 동의 문구의 링크로 연결. 전화번호는 12/16 요청으로 싣지 않음 (이메일은 world@educloud.com 으로 확정)
- **주소**: 논현로85길 46, 6층(메가존빌딩) 임시값. 지금은 사이트에 싣지 않음
- **방문자 수** TODAY/TOTAL: 12/16 요청으로 화면에서 뺌. 집계 기능을 붙이면 `.counter` 스타일을 다시 쓰면 됩니다
- **방명록 문의 폼**: 비공개 문의 폼입니다. 지금은 방문자의 메일 프로그램을 열어 world@educloud.com 으로 보내게 하고, 폼 서비스나 네이버클라우드 함수 주소를 `data-endpoint`에 넣으면 바로 전송됩니다. → [docs/contact-form.md](docs/contact-form.md)
- **개인정보처리방침** (`privacy.html`): 보유 기간은 "문의 처리 완료 후 1년"으로 확정(12/16). 남은 자리표시는 보호책임자 성명·직책, 처리 위탁 업체, 시행일
- **클라우드 탭 NETWORK 섹션**(파트너스·월드·파트너스 데이·디지털배지 카드와 2,500 · 80 · 520 · 60 수치): 12/16 요청으로 삭제
- **영어·일본어 페이지**: 메뉴에 자리만 있음(준비 중)

## 문구 원칙
- "에듀테크"라는 단어는 쓰지 않습니다(고객 요청).
- 미니홈피 감성은 빌리되 특정 서비스의 이름·로고·캐릭터·화면은 쓰지 않습니다. 캐릭터와 그림은 모두 직접 그린 것입니다.

## 도트 그림 다시 만들기
```
python3 tools/pixelart.py
```

## 기존 사이트 수집 자료
기존 educloud.com(한·영·일)에서 모은 문구, 회사 정보, 사진, 로고, 원본 HTML은 `content/`, `assets/`, `archive/original-site/`에 있습니다. 폴더별 설명은 [docs/legacy-assets.md](docs/legacy-assets.md), 확인 필요 사항은 [docs/inventory.md](docs/inventory.md)를 보세요.

## 링크 미리보기 (카카오톡 등)
- 제목은 `Educloud`, 썸네일은 `assets/img/og-image.png`(작업실 그림 전체를 1200×630 안에 여백을 두고 넣은 이미지)입니다. 이미지를 바꾸면 주소 끝 `?v=` 숫자도 올려 주세요.
- 메신저는 절대 주소만 읽어서 `index.html`의 `og:image`·`twitter:image`가 `https://educlouddotcom.vercel.app/...`로 되어 있습니다. 최종 도메인이나 호스팅(네이버클라우드 등)이 정해지면 이 주소를 바꿔 주세요.
- 카카오톡은 미리보기를 캐시합니다. 바뀐 내용이 안 보이면 카카오 개발자 사이트의 공유 디버거(developers.kakao.com/tool/debugger/sharing)에서 주소를 넣고 캐시를 초기화하세요.
