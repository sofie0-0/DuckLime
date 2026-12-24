# 덕라임 랜딩페이지

덕라임 소개 페이지의 소스입니다. React(화면을 만드는 도구)와 Vite(미리보기와 배포 파일을 만드는 도구)를 사용합니다.

## 무엇을 고치려면 어디를 보나요?

| 고치고 싶은 것 | 파일 |
| --- | --- |
| 문구, 버튼, 화면 구성 (첫 화면을 뺀 세 페이지 모두) | `source/src/main.jsx` |
| 첫 화면의 글자, 로고, 버튼 문구 | `source/src/hero-stage.jsx` |
| 첫 화면의 위치와 크기 (PC·휴대폰 따로) | `source/src/hero-layout.js` |
| 색상, 크기, 여백, 글꼴 | `source/src/style.css` |
| 픽셀아트 이미지 | `source/public/art/` |
| 브라우저 탭 제목, 검색 설명 | `source/index.html`(메인), `source/team.html`(팀 소개), `source/business.html`(비즈니스) |

"체험하기" 버튼의 게임 주소는 `main.jsx` 위쪽의 `GAME`에 있습니다.
이미지를 바꿀 때 파일 이름을 그대로 두면 코드를 고치지 않아도 됩니다.

## 내 컴퓨터에서 미리보기

[Node.js](https://nodejs.org) LTS 버전을 설치한 뒤, 터미널에서 실행합니다.

```
cd ducklime-landingpage/source
npm ci
npm run dev
```

터미널에 나오는 `http://localhost:5173` 주소를 브라우저로 엽니다. 파일을 저장하면 화면에 바로 반영됩니다.
`npm run dev`를 켜 둔 동안에는 같은 와이파이의 다른 기기에서도 미리보기에 접속할 수 있습니다.

## 팀원과 함께 수정하는 순서

1. 최신 `main`에서 새 branch(작업용 복사본)를 만듭니다. 예: `landing-hero-text`
2. 파일을 고치고 미리보기로 확인합니다.
3. commit(변경 기록 저장)하고 push(GitHub에 올리기)합니다.
4. GitHub에서 Pull Request(합치기 요청)를 만들고, 다른 팀원이 확인한 뒤 `main`에 합칩니다.

간단한 문구는 GitHub 웹에서 파일을 열고 연필 아이콘을 눌러 고칠 수 있습니다. 저장할 때 "Create a new branch"를 선택하세요.
`main.jsx` 한 파일에 문구가 모여 있으니, 같은 부분을 동시에 고치지 않도록 미리 나눠 주세요.

## 배포용 파일 만들기

`source/`에서 `npm run build`를 실행하면 `source/dist/`에 배포용 파일이 생깁니다. `dist/`는 자동으로 만들어지므로 직접 고치거나 GitHub에 올리지 않습니다.

## 주의

이 저장소는 누구나 볼 수 있습니다. 비밀번호, API key, 연락처, 사용 허가를 확인하지 않은 이미지나 폰트는 올리지 마세요.
