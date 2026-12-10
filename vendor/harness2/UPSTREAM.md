# 원본 출처 (Harness²)

- 원본: https://github.com/google-research/harness2
- 받은 커밋: `6868817518876de8fd170c6a8354daca273b6191` (2026-11-01 18:17:27 -0800)
- 받은 날: 2026-12-10
- 라이선스: Apache 2.0 (`LICENSE` 그대로 보존). 벤치마크 실행기(third_party)는 각자의 원 라이선스·PROVENANCE.md 유지.
- 구글 공식 지원 제품이 아님 (원본 README 고지).

## 뺀 것
- `assets/` (README 그림·GIF 6.8MB) — README의 그림 링크는 깨진다. 원본 저장소에서 볼 것.
- `tests/`, `.git`

## 고친 것
- 없음. 코드는 원본 그대로다. 자비스에서 쓰는 법은 `../../references/harness2.md`.

## 실행 환경 주의
- Linux + Python 3.12 + uv 전용. 이 PC(Windows)에서는 WSL 안에서만 돈다.
- 모델 실행은 Vertex AI(.env) 기준이며 과금된다. 실행기(OpenCode·Codex)의 인터넷 접근이 열려 있다.
