# 한국부동산원(REB) MCP Server

한국부동산원 OpenAPI를 활용하여 AI 에이전트가 주택동향, 부동산 거래량 등의 통계 데이터를 자율적으로 검색하고 추출할 수 있게 해주는 Model Context Protocol (MCP) 서버입니다.

## 🌟 주요 기능 (자율 주행 파이프라인)

이 서버는 3단계의 자율 탐색 구조를 제공하여 AI가 스스로 필요한 통계표를 찾고 조건에 맞춰 데이터를 추출합니다.
1. **통계 목록 탐색 (`get_reb_statistics_list`)**: 사용 가능한 전체 통계표 목록을 조회합니다.
2. **세부항목 및 조건 파악 (`get_reb_statistics_items`)**: 특정 통계표의 주기(예: 월간, 연간) 및 하위 분류(예: 지역) 구조를 파악합니다.
3. **통계 데이터 추출 (`get_reb_statistics`)**: 파악된 조건을 바탕으로 정확한 통계 원본 데이터를 추출합니다.

## 🔑 사전 준비: 인증키(API Key) 발급

이 MCP 서버를 사용하려면 한국부동산원의 OpenAPI 인증키가 필요합니다.

1. [한국부동산원 부동산 통계정보 시스템](https://www.reb.or.kr/r-one/portal/openapi/selectServicePage.do)에 접속합니다.
2. 회원가입 후 **오픈API 인증키 신청** 메뉴를 통해 키를 발급받습니다.
3. 발급받은 키를 환경 변수 `REB_API_KEY`로 설정해야 합니다.

---

## 🚀 설치 및 사용 방법 (로컬 구동 방식)

### 1. 파이썬 환경 설정

```bash
# 저장소 클론
git clone https://github.com/drtagkim/rebMCP.git
cd rebMCP

# 가상환경 생성 및 의존성 설치
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. 클라이언트 연동 가이드

이 서버는 `stdio`를 통해 로컬에서 실행하거나 `sse` 방식을 통해 원격으로 구동할 수 있습니다.
아래는 가장 일반적인 로컬(stdio) 구동 방식의 설정 방법입니다.

#### 🤖 Claude Desktop 사용자

Claude Desktop 설정 파일(`~/Library/Application Support/Claude/claude_desktop_config.json`)을 열고 아래 내용을 추가하세요.

```json
{
  "mcpServers": {
    "rebMCP": {
      "command": "/절대경로/rebMCP/venv/bin/python",
      "args": [
        "/절대경로/rebMCP/server.py"
      ],
      "env": {
        "REB_API_KEY": "발급받은_인증키_여기에_입력"
      }
    }
  }
}
```

#### ⚡️ Antigravity 사용자

Antigravity 워크스페이스 설정 파일(`~/.gemini/antigravity/mcp_config.json`)을 열고 아래와 같이 구성하세요.

```json
{
  "mcpServers": {
    "rebMCP": {
      "command": "/절대경로/rebMCP/venv/bin/python",
      "args": [
        "/절대경로/rebMCP/server.py"
      ],
      "env": {
        "REB_API_KEY": "발급받은_인증키_여기에_입력"
      }
    }
  }
}
```

> 💡 **참고**: 만약 Cloud Run 등 원격 컨테이너(`sse` 방식)로 배포하셨다면, 클라이언트 설정의 `env`가 아니라 **해당 클라우드 플랫폼 자체의 환경변수 설정**에 `REB_API_KEY`를 주입해야 합니다. (클라이언트는 `npx mcp-remote <URL>`만 담당합니다.)

---

## ☁️ Cloud Run 배포 (선택 사항)

서버를 Google Cloud Run에 배포하여 원격(SSE)으로 사용하실 분들은 다음 명령어를 참고하세요.

```bash
# gcloud CLI를 사용하여 소스 코드에서 바로 배포 (환경변수 주입 필수)
gcloud run deploy rebmcp \
  --source . \
  --region asia-northeast3 \
  --set-env-vars REB_API_KEY="여기에_키_입력" \
  --allow-unauthenticated
```

배포 후 생성된 URL 끝에 `/sse`를 붙여 클라이언트(예: `mcp-remote`)에 연결하면 됩니다.
