import os
import httpx
from fastmcp import FastMCP
from fastmcp.dependencies import Progress

mcp = FastMCP("rebMCP", tasks=True)

API_KEY = os.environ.get("REB_API_KEY")

@mcp.tool(task=True)
async def get_reb_statistics_list(
    p_index: int = 1, 
    p_size: int = 100,
    progress: Progress = Progress()
) -> dict:
    """
    한국부동산원 (REB) 서비스 통계목록 조회 API (SttsApiTbl)
    이 도구는 현재 REB API에서 조회 가능한 전체 통계표 ID (STATBL_ID) 및 통계표 메타데이터를 반환합니다.
    AI 에이전트가 어떤 통계가 가능한지 판단하기 위한 **첫 번째 탐색 단계**입니다.
    
    Args:
        p_index: 페이지 위치 (기본 1)
        p_size: 페이지당 요청숫자 (기본 100)
    """
    if not API_KEY:
        return {"error": "REB_API_KEY environment variable is not set. Please set it in your environment."}
    
    url = "https://www.reb.or.kr/r-one/openapi/SttsApiTbl.do"
    params = {
        "KEY": API_KEY,
        "Type": "json",
        "pIndex": p_index,
        "pSize": p_size
    }
    
    await progress.set_total(1)
    await progress.set_message("Requesting statistics list from REB API...")
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        await progress.increment()
        return response.json()


@mcp.tool(task=True)
async def get_reb_statistics_items(
    statbl_id: str, 
    p_index: int = 1, 
    p_size: int = 1000,
    progress: Progress = Progress()
) -> dict:
    """
    한국부동산원 (REB) 통계 세부항목 및 조건 조회 API (SttsApiTblItm)
    주어진 통계표 ID(STATBL_ID)의 조회 조건과 세부 항목(분류/항목) 정보를 파악하기 위해 호출합니다.
    통계 데이터를 추출하기 전, 자료주기, 조회 항목 등의 Context 데이터를 가져와 프롬프트를 업데이트하는 **두 번째 단계**입니다.
    
    Args:
        statbl_id: 통계표 ID (예: A_2024_00900)
        p_index: 페이지 위치 (기본 1)
        p_size: 페이지당 요청숫자 (기본 1000)
    """
    if not API_KEY:
        return {"error": "REB_API_KEY environment variable is not set. Please set it in your environment."}
    
    url = "https://www.reb.or.kr/r-one/openapi/SttsApiTblItm.do"
    params = {
        "KEY": API_KEY,
        "Type": "json",
        "STATBL_ID": statbl_id,
        "pIndex": p_index,
        "pSize": p_size
    }
    
    await progress.set_total(1)
    await progress.set_message(f"Requesting detail items for {statbl_id}...")
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        await progress.increment()
        return response.json()


@mcp.tool(task=True)
async def get_reb_statistics(
    statbl_id: str, 
    dtacycle_cd: str, 
    wrttime_idtfr_id: str, 
    p_index: int = 1, 
    p_size: int = 100,
    progress: Progress = Progress()
) -> dict:
    """
    한국부동산원 (REB) 통계 조회 조건 설정 및 데이터 추출 API (SttsApiTblData)
    이전 단계에서 수집된 통계표 ID와 자료주기 등의 조건을 바탕으로, 실제 데이터 값을 추출합니다.
    오류 처리: ERROR-310 또는 파라미터 에러 발생 시, 앞선 도구들을 통해 조건을 재확인해야 합니다.
    
    Args:
        statbl_id: 통계표 ID (예: A_2024_00900)
        dtacycle_cd: 자료주기 코드 (예: YY, MM)
        wrttime_idtfr_id: 작성시간 식별자 ID (예: 2022)
        p_index: 페이지 위치 (기본 1)
        p_size: 페이지당 요청숫자 (기본 100)
    """
    if not API_KEY:
        return {"error": "REB_API_KEY environment variable is not set. Please set it in your environment."}
    
    url = "https://www.reb.or.kr/r-one/openapi/SttsApiTblData.do"
    params = {
        "KEY": API_KEY,
        "Type": "json",
        "pIndex": p_index,
        "pSize": p_size,
        "STATBL_ID": statbl_id,
        "DTACYCLE_CD": dtacycle_cd,
        "WRTTIME_IDTFR_ID": wrttime_idtfr_id
    }
    
    await progress.set_total(1)
    await progress.set_message("Requesting data from REB API...")
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        
        await progress.increment()
        return response.json()

if __name__ == "__main__":
    # Use SSE transport to run as an HTTP server for Cloud Run
    mcp.run(transport="sse", host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
