### node_modules gitignore 처리

<br>

```bash
npm install
```

<br>

### tailwindcss 적용 방법

<br>

```bash
npx tailwindcss -i ./src/tailwindcss/input.css -o ./src/tailwindcss/output.css --watch
```
1. 해당 명령어 실행 후에 스타일 변경
2. 커스텀 디자인 `./src/tailwindcss/custom.css`에 추가 후 build 확인
3. 웹페이지에 적용되었는지 확인
4. output.css에 자동으로 rebuild 되어 있음.