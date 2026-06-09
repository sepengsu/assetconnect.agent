# AssetConnect Unity MCP Agent

이 폴더는 공식 `game4automation/realvirtual-MCP.git` Python MCP 서버를 사용해서 Unity realvirtual/game4automation 프로젝트와 연결하는 agent 구성이다.

구성은 `uv` 기반이며 역할별로 `src/client`, `src/server`, `src/agent`를 분리했다.

## 구조

```text
assetconnect.agent/
  pyproject.toml
  src/
    client/
      discovery.py       # Unity MCP port discovery
      unity_ws.py        # Unity WebSocket request helper
      check_unity.py     # Unity 연결/도구 호출 점검 CLI
      write_config.py    # MCP client config 생성
    server/
      sync_official.py   # 공식 realvirtual-MCP repo clone/pull
      run_official.py    # 공식 unity_mcp_server.py 실행 wrapper
      paths.py
    agent/
      prompts.py         # txt 요청 기반 한국어 system prompt
      state.py           # message-history 중심 session state
      cli.py             # lightweight agent shell
  vendor/
    realvirtual-MCP/     # 공식 repo local clone
```

## 1. uv 환경 준비

```powershell
cd D:\Jaewon\26_alch\Agent\assetconnect.agent
uv sync
```

agent 관련 LangGraph/LangChain 실험까지 설치하려면:

```powershell
uv sync --extra agent
```

## 2. 공식 realvirtual-MCP 동기화

공식 repo를 처음 받거나 업데이트할 때:

```powershell
uv run assetconnect-sync-official
```

현재 공식 repo:

```text
https://github.com/game4automation/realvirtual-MCP.git
```

이 repo의 `unity_mcp_server.py`를 `src/server/run_official.py`가 실행한다.

## 3. Unity 쪽 준비

Unity 2022.3.17f1에서 백포트 패키지가 들어간 프로젝트를 연다.

Unity 메뉴:

```text
Tools > realvirtual > MCP > Start Server
```

상태 확인:

```text
Tools > realvirtual > MCP > Status
```

Unity WebSocket server는 기본적으로 다음 주소를 사용한다.

```text
ws://127.0.0.1:18711/mcp
```

Unity가 다른 port를 쓰면 `%USERPROFILE%/.unity-mcp/unity-mcp-status-*.json`에서 자동 탐색한다.

## 4. Unity 연결 테스트

도구 discovery:

```powershell
uv run assetconnect-check-unity --discover
```

`make_target` 호출:

```powershell
uv run assetconnect-check-unity --make-target TestTarget01 --x 0.5 --y 0.2 --z 0.8 --ry 90
```

Unity Hierarchy에 `TestTarget01` GameObject가 생성되면 end-to-end 연결이 정상이다.

## 5. MCP 서버 실행

MCP client가 stdio로 붙을 공식 realvirtual MCP server를 실행:

```powershell
uv run assetconnect-server --project-path D:/Jaewon/26_alch/Agent/game4automation22.mcp
```

명시적으로 Unity WebSocket port를 지정하려면:

```powershell
uv run assetconnect-server --ws-port 18711
```

SSE 모드:

```powershell
uv run assetconnect-server --mode sse --http-port 8080
```

## 6. MCP client config 생성

```powershell
uv run assetconnect-write-config --project-path D:/Jaewon/26_alch/Agent/game4automation22.mcp
```

생성 파일:

```text
config/mcp-client-config.json
```

예시 파일:

```text
mcp-client-config.example.json
```

## 7. Agent scaffold

붙여넣은 txt의 방향을 반영했다.

- system prompt는 server가 아니라 client/agent 쪽에 둔다.
- session state는 메시지 기록 중심으로 둔다.
- 이미지, 위치, STT 같은 context는 message history에 넣는 방식으로 확장한다.

프롬프트 확인:

```powershell
uv run assetconnect-agent --prompt
```

도구 직접 호출:

```powershell
uv run assetconnect-agent --call make_target --args "{\"targetName\":\"AgentTarget01\",\"x\":0.5,\"y\":0.2,\"z\":0.8}"
```

## 8. MCP client에 등록할 예시

```json
{
  "mcpServers": {
    "assetconnect-unity": {
      "command": "D:/Jaewon/26_alch/Agent/assetconnect.agent/.venv/Scripts/python.exe",
      "args": [
        "-m",
        "server.run_official",
        "--project-path",
        "D:/Jaewon/26_alch/Agent/game4automation22.mcp"
      ],
      "env": {
        "UNITY_MCP_PROJECT_PATH": "D:/Jaewon/26_alch/Agent/game4automation22.mcp"
      }
    }
  }
}
```

## 참고

- 공식 server 자체는 `src/server/run_official.py`가 wrapper로 실행한다.
- Unity 직접 점검용 client는 `src/client`에 있다.
- AI agent 방향성은 `src/agent`에 있다.
- 공식 repo의 embedded Python 런타임과 `Lib` 폴더는 git 추적에서 제외했다. 이 프로젝트는 `uv` 환경을 사용한다.
