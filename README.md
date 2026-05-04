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

## 🚀 설치 및 클라이언트 연동 가이드

현재 이 서버는 Google Cloud Run에 원격(SSE) 방식으로 배포되어 있습니다.
소스 코드를 별도로 다운로드하거나 파이썬 환경을 구성할 필요 없이, **`npx` 명령어**를 통해 간편하게 클라이언트와 연동할 수 있습니다. (※ Node.js 설치 필수)

각 MCP 클라이언트(Claude Desktop, Antigravity 등)의 설정 파일에 사용하는 운영체제(OS)에 맞춰 아래 JSON 내용을 추가하세요.

### 🍎 Mac / Linux 환경

Mac 환경에서는 `npx` 명령어 위치와 `PATH` 환경 변수가 필요할 수 있습니다.

```json
{
  "mcpServers": {
    "rebMCP": {
      "command": "/opt/homebrew/bin/npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://rebmcp-mjccjpapta-du.a.run.app/sse"
      ],
      "env": {
        "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin",
        "REB_API_KEY": "발급받은_인증키_여기에_입력"
      }
    }
  }
}
```

### 🪟 Windows 환경

Windows 환경에서는 명령어 호출 시 확장자가 포함된 `npx.cmd`를 사용해야 합니다.

```json
{
  "mcpServers": {
    "rebMCP": {
      "command": "C:\\Program Files\\nodejs\\npx.cmd",
      "args": [
        "-y",
        "mcp-remote",
        "https://rebmcp-mjccjpapta-du.a.run.app/sse"
      ],
      "env": {
        "REB_API_KEY": "발급받은_인증키_여기에_입력"
      }
    }
  }
}
```
> 💡 **주의**: 만약 `command` 경로가 다르다면 본인 PC의 Node.js 설치 경로에 맞춰 수정해 주세요.

---

## 👨‍💻 Developer & Reference

**Data Wise Lab Co.**  
대표이사 김태경 (경희대학교 빅데이터응용학과 교수)  
*2026년 5월*

> ⚠️ 이 MCP는 부동산원 데이터 거버넌스 관련 프로젝트의 결과물 중 하나입니다. 본 MCP는 한국부동산원의 공식 MCP가 아님을 알려드립니다.
> ⚠️ **Notice**: This cloud-hosted server may be suspended or shut down at any time without prior notice.

### Reference
T. Kim. (2026). *rebMCP: A Model Context Protocol Server for Korea Real Estate Board (REB) Statistics OpenAPI*. GitHub repository. https://github.com/drtagkim/rebMCP
