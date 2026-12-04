# Node.js용 안전한 멀티 스테이지 Dockerfile

**먼저 써 보고, 나중에 설치하세요.** 클릭 한 번, 설치할 것 없음: GitHub가 이미지 세 개를 빌드해 실제 수치를 보여 줍니다.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> [영어 버전](../../README.md)만이 기준입니다.

## 1. 테스트 (30초, 설치 불필요)

1. 이 저장소의 **Actions** 탭을 엽니다.
2. 왼쪽 목록에서 **launchtest**를 선택합니다.
3. **Run workflow**를 누르고, 끝난 실행을 열어 **Summary**를 확인합니다.

이슈에 `/launchtest`라고 댓글을 달아도 됩니다(소유자, 멤버, 협업자만 가능).

### 결과 (2026년 12월 4일 실제 실행)

| 이미지 | 크기 | 실행 사용자 | npm 포함 |
|---|---:|---:|:---:|
| 기존 단일 스테이지, `node:26` | 426 MB | root (UID 0) | 있음 |
| 단일 스테이지, `node:26-alpine` | 61 MB | root (UID 0) | 있음 |
| **이 저장소** | **60 MB** | **권한 없는 사용자 (UID 1001)** | **없음** |

- **용량:** 기존 이미지 대비 366MB 절감(85%). 단일 스테이지 Alpine과 비교하면 차이는 약 1MB뿐입니다. 이미지를 작게 만드는 것은 멀티 스테이지가 아니라 Alpine입니다.
- **보안:** 프로세스가 root로 실행되지 않고, 패키지 매니저를 제거했으며, 설치 스크립트를 끄고, 시그널은 `tini`가 처리합니다.
- 실행할 때마다 다시 측정하므로 수치가 조금 다를 수 있습니다.

## 2. 설치와 사용

Docker가 필요합니다.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

예제 앱은 `http://localhost:3000/health`에서 응답합니다. 자신의 앱에 쓰려면 `src/server.js`와 `package.json`의 `build` 스크립트를 바꾸세요.

## 3. 구성

| 단계 | 역할 |
|---|---|
| `deps` | 프로덕션 의존성만 설치, 스크립트 비활성화 |
| `build` | 개발 의존성을 설치하고 `dist/`로 빌드 |
| `runtime` | 결과물을 복사하고 npm과 yarn을 제거한 뒤 `nodejs` 사용자로 실행 |

## 4. 한계

- 예제 앱은 일부러 아주 작게 만들었습니다. 실제 앱은 더 큽니다.
- 위험을 줄여 줄 뿐 보안을 보장하지는 않습니다. 최종 이미지를 스캔하고 베이스 이미지를 최신으로 유지하세요.
- 보안 문제: [SECURITY.md](../../SECURITY.md)를 보세요.

## 라이선스

[PolyForm Strict 1.0.0](../../LICENSE): 개인 및 비상업적 용도는 무료입니다. **배포, 수정, 2차 저작물 제작은 금지됩니다.** 상업적 사용은 저작자의 별도 라이선스가 필요합니다. 이슈를 열어 문의하세요.

참고: GitHub 약관상 누구나 공개 저장소를 포크할 수 있으며, 포크의 사용에도 라이선스가 적용됩니다.
