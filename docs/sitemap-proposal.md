# 새 사이트 메뉴 구조 제안

기존 원페이지 구성을 살리되, 사업 분야가 둘(에듀테크 클라우드, AI 음악 제작)이 되므로 "사업분야" 메뉴로 묶는 안입니다.

```
홈
├─ 메인 배너 (두 사업을 함께 소개)
├─ 회사 소개 요약 + 통계
├─ 사업분야 카드 2개 → 각 상세로 이동
├─ 행사·포트폴리오 하이라이트
├─ 추천사
└─ 파트너사 로고

회사소개        ← content/site-text.json: about, why_choose_us, stats
사업분야
├─ 에듀테크 클라우드 컨설팅   ← services, about.pillars, 배너 이미지
├─ 에듀클라우드 파트너스·월드 ← why_choose_us, partners_section, partners.json, events-gallery.json
└─ AI 음악 제작 (신규)        ← content/ai-music.md (자료 받는 대로 채움)
포트폴리오      ← events-gallery.json (추후 AI 음악 작품 탭 추가)
문의하기        ← 실제 연락처 필요 (inventory.md 4-1)
언어: 한국어 / English / 日本語 (기존 3개 언어 문구 보유)
```

참고: 영어·일본어 문구는 기존 내용이 있지만 AI 음악 제작 부분은 새로 번역이 필요합니다.
