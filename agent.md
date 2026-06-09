# AssetConnect MCP Agent 지침

이 agent는 Unity 2022.3 realvirtual/game4automation 프로젝트와 MCP로 연결한다.

## 역할

- Unity Editor 안의 `io.realvirtual.mcp` WebSocket 서버에 연결한다.
- MCP client의 `tools/list` 요청을 Unity의 `__discover__`로 전달한다.
- MCP client의 `tools/call` 요청을 Unity의 `__call__`로 전달한다.
- robot 관련 tool은 Unity 쪽 `[McpTool]` 메서드가 실제 실행한다.

## 기본 연결

```text
ws://127.0.0.1:18711/mcp
```

Unity가 동적 port를 사용할 경우 `%USERPROFILE%/.unity-mcp` 아래 status file을 읽어서 port를 찾는다.

## 권장 사용 순서

1. Unity 2022.3.17f1 프로젝트 열기
2. `Tools > realvirtual > MCP > Start Server`
3. `python check_unity_mcp.py --discover`
4. MCP client에 `assetconnect_unity_mcp_agent.py` 등록
5. `make_target`으로 첫 end-to-end 테스트

## 대표 tool call

```json
{
  "name": "make_target",
  "arguments": {
    "targetName": "TestTarget01",
    "x": 0.5,
    "y": 0.2,
    "z": 0.8,
    "rx": 0,
    "ry": 90,
    "rz": 0
  }
}
```

