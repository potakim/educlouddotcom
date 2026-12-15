# 기존 사이트 자료 목록과 확인 사항

## 1. 사이트 개요
- 한 페이지(원페이지) 구성, Bootstrap 무료 템플릿 "NewBiz" 기반, 제작 표기 "Designed by Dvconsulting".
- 언어: 한국어(`/`), 영어(`/en/`), 일본어(`/jp/`). 세 언어 모두 내용 구성이 같습니다.
- 메뉴: Home · About Us · Services · Portfolio · Contact Us · 언어 선택
- 로고 표기: 텍스트 `EDUCLOUD`+위첨자 `KO`(영어판 `EN`, 일본어판 `JP`). 이미지 로고는 없습니다.

## 2. 섹션별 내용 (문구는 `content/site-text.json`)
| 섹션 | 내용 |
|---|---|
| 메인 배너 | "Educloud는 글로벌 교육분야에 대하여 아마존 AWS, Google Cloud, IBM Cloud, 그 외 클라우드 도입에 대해 … 클라우드 도입 컨설팅 서비스를 제공합니다." (문구가 이미지 안에 들어 있음) |
| About Us | 회사 소개 1문단 + Sales / Marketing / Support |
| Services | 서비스 수준에 맞는 컨설팅, 비용절감, 서비스 설계, 전문가그룹 지원, 글로벌 에듀테크 협력, 기술지원 서비스(24x7x365) |
| Why choose us | 에듀클라우드 파트너스, ETSA, 에듀클라우드 월드·파트너스 데이 |
| 통계 | 참가자 2,500 · 연사 80 · 에듀테크 기업 520 · 파트너 60 |
| Portfolio | 행사 사진 31장 → educloudworld.com 기사 4건(archives/1152, 1186, 1213, 1226) 연결 |
| 추천사 | 이성도(천재교육 에듀테크센터 팀장), 구민규(디비스쿨 대표), 안성찬(클래스큐브 대표), 김성수(디앤소프트 대표) |
| Contact Us | 이름·이메일·제목·메시지 입력 폼 (전송 기능은 연결되어 있지 않음) |
| Educloud Partners | 연회원제 소개 문구 + 파트너사 로고 50개 |

## 3. 브랜드 요소
- 아이콘: `assets/brand/educloud-cloud-icon.png` (파란 원 안 흰 구름, 798×800). 기존 사이트의 파비콘이며 사실상 유일한 로고 이미지입니다.
- 주요 색상: 메인 블루 `#007bff`, 진한 블루 `#0067d5`, 연한 블루 `#74b5fc` / `#d6eaff` / `#ecf5ff`, 남색 텍스트 `#283d50`, `#1f2d3c`, 회색 `#45515f`. 메인 배너 배경은 짙은 차콜(약 `#1f1f1f`).
- 서체: 제목 Montserrat, 본문 Open Sans (Google Fonts). 한글 전용 서체는 지정되어 있지 않음.

## 4. 확인이 필요한 사항
1. **연락처가 사이트에 없습니다.** 숨은 영역까지 봤지만 템플릿 예시값(뉴욕 주소, info@example.com)뿐입니다. 대신 공개 기업정보 사이트에서 회사 정보를 찾아 `content/company-info.json`에 넣었습니다: 법인명 (주)에듀클라우드닷컴 / EduCloud.com Co., Ltd., 대표 조성훈, 설립 2015-02-05. 주소는 두 곳으로 다르게 나왔는데(사람인: 논현로85길 46 메가존빌딩 6층, 잡코리아: 테헤란로20길 5 삼한빌딩 5층), **메가존빌딩 6층으로 임시 확정**했습니다(최종 확인 예정). 전화·이메일·사업자등록번호는 어디에도 공개되어 있지 않습니다.
2. **로고 원본이 서버에도 없습니다.** 서버의 이미지 폴더 전체 목록까지 확인했는데 `logo.png`/`logo.psd`는 템플릿 기본 "NEWBIZ" 로고였습니다. 쓸 수 있는 것은 구름 아이콘(`assets/brand/educloud-cloud-icon.png`), 180px 앱 아이콘, 32px 옛 파비콘입니다. 잡코리아와 이벤터스에 등록된 회사 로고 주소는 `company-info.json`에 적어 두었습니다(작업 환경에서 내려받기 불가). 벡터(AI/SVG) 원본을 받는 것이 가장 좋습니다.
3. **추천사 사진 순서:** 원본 HTML에서 사진 `client-2.png`는 이성도, `client-1.png`는 구민규, `client-3.png` 안성찬, `client-4.png` 김성수에 연결되어 있습니다(`site-text.json`에 반영). 재사용 전 본인 동의와 직함이 지금도 맞는지 확인이 필요합니다.
4. **통계 수치와 파트너 목록이 오래되었을 수 있습니다.** 행사 사진은 2019년 전후 자료입니다.
5. **링크 정리:** 파트너 `misoa`는 링크가 비어 있고, `imagemining.co.kr`은 링크가 잘못되어(`…co.kr.png`) 링크 없이 정리했습니다. 몇몇 로고는 외부 사이트가 이미 바뀌었을 수 있습니다.
6. **문구 오탈자:** 한국어 서비스 설명의 "에듀클라드"는 "에듀클라우드"의 오타입니다(원문 그대로 보관).
7. **배너 속 클라우드사 로고**(AWS, Google Cloud, IBM, Alibaba, KT, NAVER, TOAST)는 각 회사 상표이므로 새 디자인에서 쓸 때 사용 지침을 확인하세요.
8. 행사 기사(educloudworld.com) 본문은 이번 작업 환경에서 접속이 막혀 수집하지 못했습니다. 필요하면 추가로 가져오겠습니다.

## 5. 서버에서 추가로 찾은 자료
- `assets/banners/Educloud_Banners_1.0-draft.jpg`: 메인 배너 초안(제목이 예시 문구 상태, 한글 설명은 실제 문구).
- `assets/brand/apple-touch-icon-180.png`, `assets/brand/favicon-32-old.png`.
- `img/clients/client-1~8.png`(myob, Lilly 등)와 `team-*.jpg`, `testimonial-*.jpg`는 템플릿 샘플이라 제외했습니다.

## 6. 제외한 자료
- `img/logo.png`(NEWBIZ 템플릿 로고), `img/team-1.jpg`(템플릿 샘플 인물), `slider-02/03.svg`(빈 자리표시 이미지), 템플릿 예시 문구.
