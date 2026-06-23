# AI 발표 대본·과제 초안 생성기

## 프로젝트 설명
이 웹사이트는 사용자가 입력한 수업 자료나 발표 자료 내용을 바탕으로
짧은 요약, 발표 대본, 보고서 초안을 생성하는 Flask 기반 웹서비스입니다.

## 실행 방법

### 1. 필요한 패키지 설치
pip install -r requirements.txt

### 2. 서버 실행
python app.py

### 3. 접속
브라우저에서 아래 주소 접속

http://127.0.0.1:5000

## 배포 방법
Render 또는 다른 웹 배포 서비스를 이용하여 배포할 수 있습니다.

## 파일 구성
- app.py : Flask 서버 및 텍스트 생성 로직
- templates/index.html : 웹 화면
- requirements.txt : 필요한 라이브러리
- README.md : 실행 설명