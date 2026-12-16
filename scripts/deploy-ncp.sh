#!/usr/bin/env bash
# 네이버클라우드 Object Storage에 사이트 파일 올리기 (S3 호환 API, AWS CLI 필요)
# 사용법: AWS_PROFILE=ncp ./scripts/deploy-ncp.sh <버킷이름> [--dryrun]   (키는 aws configure --profile ncp 로 내 컴퓨터에만 저장)
set -euo pipefail

BUCKET="${1:?버킷 이름을 적어 주세요. 예) ./scripts/deploy-ncp.sh educloud-www}"
DRY="${2:-}"
ENDPOINT="${NCP_OS_ENDPOINT:-https://kr.object.ncloudstorage.com}"
export AWS_DEFAULT_REGION="${AWS_DEFAULT_REGION:-kr-standard}"
cd "$(dirname "$0")/.."

command -v aws >/dev/null || { echo "AWS CLI가 필요해요: https://aws.amazon.com/cli/"; exit 1; }

COMMON=(--endpoint-url "$ENDPOINT" --acl public-read --delete
  --exclude '*' --include 'index.html' --include 'home.html' --include 'privacy.html' --include 'css/*' --include 'js/*' --include 'assets/*'
  --exclude '*.md' --exclude '*LICENSE' $DRY)

# 1) 글꼴·이미지·사진: 오래 캐시 (30일)
aws s3 sync . "s3://$BUCKET" "${COMMON[@]}" --exclude '*.html' --exclude 'css/*' --exclude 'js/*' \
  --cache-control 'public, max-age=2592000'

# 2) CSS·JS: 하루
aws s3 sync . "s3://$BUCKET" --endpoint-url "$ENDPOINT" --acl public-read $DRY \
  --exclude '*' --include 'css/*' --include 'js/*' --cache-control 'public, max-age=86400'

# 3) HTML: 짧게 (5분), 마지막에 올려서 새 자산이 먼저 준비되게 함
for f in index.html home.html privacy.html; do
  aws s3 cp "$f" "s3://$BUCKET/$f" --endpoint-url "$ENDPOINT" --acl public-read $DRY \
    --content-type 'text/html; charset=utf-8' --cache-control 'public, max-age=300'
done

echo "완료. Global Edge를 쓰면 캐시 퍼지를 해 주세요."
