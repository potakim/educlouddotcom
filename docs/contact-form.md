# Contact(문의 폼) 메일 연결

## 지금 설정: Web3Forms (12/16)

`index.html` Contact 탭의 편지 폼은 **비공개 문의 폼**입니다. 보내기를 누르면 Web3Forms(`https://api.web3forms.com/submit`)로 JSON을 보내고, Web3Forms가 `world@educloud.com`으로 메일을 전달합니다. 방문자 쪽 메일 앱은 필요 없습니다.

```html
<form class="letter" data-contact data-endpoint="https://api.web3forms.com/submit" data-key="(Access Key)" data-mailto="world@educloud.com">
```

- `data-key`: Web3Forms Access Key. 공개용 키라 페이지에 넣어도 됩니다. 받는 메일 주소는 Web3Forms 대시보드에서 정합니다.
- 보내는 필드: `access_key`, `subject`("[홈페이지 문의] 이름"), `from_name`, `이름`, `회사·소속`, `email`(답장 주소로 쓰임), `내용`, `보낸 페이지`, `botcheck`(스팸 방지 숨은 칸).
- 실패하면 화면에 "메일 앱으로 보내기" 링크가 나옵니다.
- Web3Forms는 문의 내용을 저장하지 않고 전달만 합니다(서버: 미국). 개인정보처리방침 5번에 위탁·국외 전송으로 적어 두었습니다.
- 다른 방식으로 바꾸려면 아래 이전 안내를 참고하세요. `data-endpoint`를 비우면 메일 앱 방식으로 돌아갑니다.

---

## (이전 안내) 다른 전송 방식

전송 방식은 `home.html`의 폼 속성 두 개로 정합니다.

```html
<form class="letter" data-contact data-endpoint="" data-mailto="world@educloud.com">
```

| 설정 | 동작 |
|---|---|
| `data-endpoint` 비움 (지금 상태) | 방문자 컴퓨터의 메일 프로그램이 열리고, 받는 사람·제목·본문이 채워진 상태가 됩니다. 방문자가 직접 [보내기]를 눌러야 하고, 메일 앱이 없으면 안내 문구가 나옵니다. 설정 없이 바로 쓸 수 있습니다. |
| `data-endpoint`에 주소 입력 | 폼 내용을 그 주소로 JSON POST 합니다. 성공하면 화면에 "편지가 잘 도착했어요"가 뜹니다. 아래 A 또는 B 중 하나를 쓰면 됩니다. |

보내는 JSON 필드: `topic`, `name`, `company`, `email`, `phone`, `message`, `page`, `_subject`, `_gotcha`(스팸 방지용, 사람은 비워 둠)

---

## A. 폼 서비스 사용 (가장 빠름, 서버 없음)

Formspree 같은 폼 전송 서비스를 쓰는 방법입니다.

1. 서비스에 `world@educloud.com`으로 가입하고 새 폼을 만듭니다.
2. 받은 주소(예: `https://formspree.io/f/xxxxxxx`)를 `data-endpoint`에 넣습니다.
3. 서비스 화면에서 허용 도메인을 홈페이지 주소로 제한합니다.

- 장점: 10분이면 연결됩니다. 스팸 필터와 수신 기록도 제공됩니다.
- 확인할 점: 무료 요금제는 월 전송 건수에 제한이 있습니다. 문의 내용이 해외 서비스를 거쳐 갑니다. 개인정보 처리방침에 처리 위탁 사실을 적어야 할 수 있습니다.

## B. 네이버클라우드로 직접 연결 (Cloud Functions + Cloud Outbound Mailer)

배포를 네이버클라우드로 할 계획이라면, 메일 전송도 네이버클라우드 안에서 처리할 수 있습니다. 코드는 `server/ncp-contact/index.js`에 있습니다.

1. **Cloud Outbound Mailer 신청**: 콘솔에서 상품을 신청하고 발신 도메인 `educloud.com`을 등록합니다. DNS에 SPF·DKIM 레코드를 추가해 도메인 인증을 마칩니다. 인증하지 않은 도메인으로 보낸 메일은 스팸함으로 가기 쉽습니다.
2. **서브 계정 API 키 만들기**: Sub Account에서 Cloud Outbound Mailer 권한만 있는 계정을 만들고 Access Key와 Secret Key를 발급합니다. 메인 계정 키는 쓰지 마세요.
3. **Cloud Functions 액션 만들기**: 런타임은 Node.js로 하고, `server/ncp-contact/index.js` 내용을 붙여 넣습니다. 기본 파라미터에 아래 값을 넣습니다.
   - `NCP_ACCESS_KEY`, `NCP_SECRET_KEY`
   - `SENDER_ADDRESS`: 예) `no-reply@educloud.com`. 1에서 인증한 도메인 주소여야 합니다.
   - `TO_ADDRESS`: `world@educloud.com`
   - `ALLOWED_ORIGIN`: 예) `https://www.educloud.com`
4. **API Gateway 연결**: 액션을 POST 메서드로 노출하고, 홈페이지 도메인에서 호출할 수 있도록 CORS를 허용합니다. 함수는 CORS 헤더와 OPTIONS 응답을 직접 돌려줍니다.
5. 발급된 API 주소를 `home.html`의 `data-endpoint`에 넣고 배포합니다.
6. **실제로 한 통 보내 보고** world@educloud.com에 도착하는지 확인합니다. 스팸함도 함께 확인하세요.

- 장점: 데이터가 국내 클라우드 안에서만 처리됩니다. 사용량에 따라 비용이 나옵니다(소량이면 매우 적음).
- 확인할 점: 도메인 인증과 API Gateway 설정을 해야 합니다. 이 코드는 오프라인 검사(입력 검사, 스팸 칸, 본문 이스케이프)만 거쳤고, 실제 네이버클라우드 계정으로 보내 보는 시험은 아직 하지 않았습니다.

## 공통 확인 사항
- 폼의 개인정보 동의 문구에 적힌 보유 기간 `[1년]`은 회사 정책에 맞게 정해 주세요.
- 홈페이지 하단에 개인정보 처리방침 링크를 두는 것을 권장합니다.
