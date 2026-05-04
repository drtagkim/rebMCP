import os
import httpx
from fastmcp import FastMCP
from fastmcp.dependencies import Progress

mcp = FastMCP("rebMCP", tasks=True)

API_KEY = os.environ.get("REB_API_KEY")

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
    한국부동산원 (REB) 통계조회 API (SttsApiTblData)
    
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
