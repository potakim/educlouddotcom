# 네이버클라우드 배포 (Object Storage + Global Edge)

이 사이트는 빌드 과정이 없는 정적 파일이라서 **Object Storage 정적 웹사이트 호스팅**에 올리고, **Global Edge(CDN)** 를 앞에 두면 됩니다. 순서는 [네이버클라우드 정적 웹사이트 호스팅 가이드](https://guide.ncloud-docs.com/docs/ncloudstorage-webhosting)를 따랐습니다.

## 1. 버킷 준비 (콘솔에서 한 번)
1. Object Storage에서 버킷을 만듭니다. 예) `educloud-www`
2. 퍼블릭 액세스 차단에서 `BlockPublicPolicy`와 `RestrictPublicBuckets`를 해제합니다.
3. 익명 읽기를 허용하는 **버킷 정책**을 저장합니다. 정책이 없으면 모든 요청이 403을 받습니다.
4. 버킷 상세의 **정적 웹사이트 호스팅**을 켜고 "이 버킷에서 웹사이트 호스팅"을 고릅니다. 인덱스 문서는 `index.html`로 지정합니다.
   - 오류 문서를 지정할 수 있지만 4xx 오류에만 적용됩니다.

## 2. 파일 올리기
Object Storage는 S3 호환 API를 지원하므로 AWS CLI로 올릴 수 있습니다. API 인증키는 Object Storage 권한만 있는 서브 계정 키를 씁니다.

```bash
export AWS_ACCESS_KEY_ID=...        # 네이버클라우드 Access Key
export AWS_SECRET_ACCESS_KEY=...    # Secret Key
./scripts/deploy-ncp.sh educloud-www
```

스크립트는 사이트 파일만 올립니다(`tools/`, `server/`, `docs/`, `.git` 제외). 파일 종류별로 Content-Type과 캐시 기간을 지정합니다. HTML은 짧게 캐시하고, 글꼴·이미지는 길게 캐시합니다.

## 3. Global Edge(CDN) 연결
1. Global Edge에서 엣지를 만들고, 원본 주소에 **정적 웹사이트 엔드포인트**를 넣습니다.
2. `Forward Host Header`는 `Origin Hostname`으로 설정합니다.
3. 원본 연결은 **HTTP**로 합니다. 정적 웹사이트 엔드포인트는 HTTPS를 지원하지 않습니다.
4. 방문자용 HTTPS와 인증서는 Global Edge에서 설정합니다.

## 4. 도메인 연결
- `www.educloud.com`을 CNAME으로 **Global Edge 주소**에 연결합니다. 버킷 엔드포인트에 직접 연결하면 안 됩니다.
- 기존 사이트를 운영 중이면, 새 엣지에서 동작을 확인한 뒤 DNS를 바꾸세요.

## 5. 배포 후 확인
- `/`, `/#music`, `/privacy.html`이 열리는지 확인합니다.
- 글꼴과 사진이 보이는지 확인합니다.
- BGM 재생과 방명록 폼 전송을 확인합니다.
- 파일을 고친 뒤에는 Global Edge에서 캐시 퍼지(purge)를 해야 바로 반영됩니다.
