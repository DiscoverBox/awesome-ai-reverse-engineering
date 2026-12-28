<div align="center">

# Awesome AI Reverse Engineering

A curated list of AI-assisted reverse engineering tools, MCP servers, skills, and agents

[简体中文](README.md) | English

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

</div>

## About

Awesome AI Reverse Engineering collects AI-assisted tools for JavaScript and the web, native binaries, Android and iOS, browser automation, network traffic, and device protocols.

The list includes MCP servers, skills, plugins for IDA Pro, Ghidra, Binary Ninja, and JADX, as well as agents and desktop workstations.

> **Scope of use:** For owned systems, explicitly authorized security testing, digital forensics, education and training, and defensive security research only.

## Tool Types

| Type | Purpose |
| --- | --- |
| MCP Server | Exposes browser, decompiler, debugger, or device capabilities to AI systems |
| Skill | Gives AI systems analysis methods, task procedures, decision criteria, and output conventions |
| IDE / RE Plugin | Integrates AI capabilities into tools such as IDA, Ghidra, JADX, and Binary Ninja |
| Agent | Plans tasks, invokes tools, verifies results, and produces reports based on a goal |
| Desktop Workstation | Combines traffic capture, browser control, hooking, AI analysis, and result management in one application |
| Knowledge Base | Provides vulnerability patterns, cases, and testing ideas without performing analysis directly |

> MCP connects AI systems to analysis tools, skills define analysis methods, and agents handle planning, execution, and verification.

## Contents

- [Quick Selection](#quick-selection)
- [Vendor Interfaces](#vendor-interfaces)
- [JavaScript and Web Reverse Engineering](#javascript-and-web-reverse-engineering)
- [IDA Pro Ecosystem](#ida-pro-ecosystem)
- [Ghidra Ecosystem](#ghidra-ecosystem)
- [Binary and Native Reverse Engineering](#binary-and-native-reverse-engineering)
- [General Agents, Platforms, and Knowledge Bases](#general-agents-platforms-and-knowledge-bases)
- [Android and iOS Security Analysis](#android-and-ios-security-analysis)
- [Browser Automation, Traffic, and Protocol Analysis](#browser-automation-traffic-and-protocol-analysis)
- [Foundational Reverse Engineering Tools (Non-AI)](#foundational-reverse-engineering-tools-non-ai)
- [Watchlist](#watchlist)
- [Resources and Verification Examples](#resources-and-verification-examples)
- [Evaluation Criteria](#evaluation-criteria)
- [Acceptable Use](#acceptable-use)
- [Contributing](#contributing)

## Quick Selection

### Web and Browsers

| Need | Recommended Project |
| --- | --- |
| Locate common web signatures, parameters, and cookies | [JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp) |
| Comprehensive JS, WASM, AST, and network analysis | [jshookmcp](https://github.com/vmoranv/jshookmcp) |
| Wrap browser encryption functions as APIs | [js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill) |
| Turn website traffic into reusable API clients | [reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) |
| Collect evidence and prepare for local reproduction | [JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp) (source/network exports) |
| Trace request dependencies in HAR files and scripts | [spider-king-skill](https://github.com/aoyunyang/spider-king-skill) |
| Isolate browser sessions and proxy settings | [Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp) |
| Inspect JavaScript breakpoints and call stacks in Firefox-based browsers | [camoufox-reverse-mcp](https://github.com/WhiteNightShadow/camoufox-reverse-mcp) |
| Trace JS, JSVMP, and WASM at the engine level | [Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse) |

### IDA and Ghidra

| Need | Recommended Project |
| --- | --- |
| Use AI with IDA 9.4+ in GUI or headless mode | [Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp) |
| Read and write IDA databases through live SQL | [IDASQL](https://github.com/allthingsida/idasql) (CLI / HTTP / MCP; IDA 9.2–9.5) |
| Use third-party IDA MCP through idalib | [IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp) (use `idalib-mcp`; prefer the official server for new setups) |
| Export IDA data for analysis by an AI coding tool | [IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP) |
| Run IDA as a headless service | [ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs) (v9.5.x targets IDA 9.5; older IDA versions need matching releases) |
| Analyze several IDA instances in parallel | [ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp) |
| Use multiple AI models directly inside IDA | [Gepetto](https://github.com/JusticeRage/Gepetto) (requires IDA/Hex-Rays; supports local models) |
| Use AI with Ghidra in GUI or headless mode | [Ghidra MCP Server](https://github.com/bethington/ghidra-mcp) |
| Use local or cloud models inside Ghidra | [GhidrAssist](https://github.com/symgraph/GhidrAssist) |
| Query Ghidra from the CLI for structured results | [ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc) |

### Binaries and Native Programs

| Need | Recommended Project |
| --- | --- |
| Connect radare2 to AI agents | [Radare2 MCP Server](https://github.com/radareorg/radare2-mcp) |
| Integrate AI with Binary Ninja 6.0 | [Binary Ninja built-in MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) |
| Query an open Binary Ninja database from the CLI | [bn](https://github.com/banteg/bn) (requires the GUI, works with a Personal license) |
| Investigate WinDbg dumps, user-mode targets, and kernel debugging | [Official WinDbg MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) |
| Debug in x64dbg or x32dbg | [x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server) (native plugin) or [x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp) |
| Analyze process memory through Cheat Engine | [Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) |
| Decompile .NET code and compare assemblies or versions | [DecompilerServer](https://github.com/pardeike/DecompilerServer) (requires .NET 10) |
| Deobfuscate Python code with AI assistance | [de4py](https://github.com/Fadi002/de4py) |
| Run local agentic reversing with evidence management | [REA](https://github.com/morluto/rea) |
| Combine malware, forensics, and binary analysis | [Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP) |

### Mobile

| Need | Recommended Project |
| --- | --- |
| Extract Android APIs and analyze call chains | [Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) |
| Analyze APK/DEX files without a GUI | [jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp) |
| Perform interactive AI analysis in JADX | [JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp) |
| Decode, inspect Smali, and rebuild APKs with Apktool | [Official Apktool CLI](https://github.com/iBotPeaches/Apktool) + coding agent (not MCP) |
| Reverse Android native SO (.so) libraries | [SOMCP](https://github.com/bilieebiliee1-design/SOMCP) |
| Run full-stack multi-device Android analysis | [FIRERPA](https://github.com/firerpa/lamda) |

### Traffic and Protocols

| Need | Recommended Project |
| --- | --- |
| Connect an existing HTTP proxy to an AI client | [Burp Suite](https://github.com/PortSwigger/mcp-server), [HTTP Toolkit](https://github.com/httptoolkit/httptoolkit-server), [Reqable](https://github.com/reqable/reqable-mcp-server) |
| Inspect, modify, and replay mitmproxy traffic | [mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp) |
| Analyze PCAP and PCAPNG captures offline | [Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP) (requires tshark) |
| Infer device protocols from USB captures | [usb-rea](https://github.com/emirmrkaljevic/usb-rea) (alpha) |
| Use an all-in-one protocol analysis workstation | [Anything Analyzer](https://github.com/Mouseww/anything-analyzer) |

## Vendor Interfaces

| Interface | Capabilities and version requirements | Selection constraints |
| --- | --- | --- |
| [Binary Ninja built-in MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) | GUI MCP since 6.0, including Free; headless MCP uses stdio | The headless binary ships with Commercial and Ultimate on macOS/Linux. Native Windows packages do not yet include it; use the GUI interface or Linux/WSL |
| [Official WinDbg MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) | WinDbg 1.2610.1001.0+; connects to an active debugger session for dumps, live targets, and TTD | Officially supports VS Code Copilot and Copilot CLI. Check other clients' compatibility and MCP sampling protections separately. [Diagnostician](https://github.com/microsoft/win-dev-skills/tree/main/plugins/windbg) provides an investigation workflow; this is a separate implementation from the third-party WinDbg MCP on the watchlist |
| [JEB built-in MCP server](https://pnfsoftware.com/jeb/manual/mcp/) | GUI; headless `-c --mcp` since 5.41; APK analysis added in 5.47, DEX bytecode insertion and asynchronous scripts in 5.48 | Requires the respective JEB license. Compare third-party plugins for distinct capabilities. [Version history](https://pnfsoftware.com/jeb/changelog) |
| [PortSwigger Burp MCP extension](https://github.com/PortSwigger/mcp-server) | Connect a Burp Suite session to an MCP client over Streamable HTTP or SSE; Burp Suite Professional 2026.12.1+ also includes [built-in Burp MCP](https://portswigger.net/burp/documentation/desktop/tools/burp-mcp) | The extension is installed separately; built-in Burp MCP is Professional-only, requires signing in to a PortSwigger account with AI features enabled, and listens on localhost only |
| [HTTP Toolkit MCP](https://github.com/httptoolkit/httptoolkit-server) | Expose traffic analysis tools to AI clients with `httptoolkit-server mcp` ([official MCP guide](https://httptoolkit.com/docs/guides/mcp/)) | Requires the desktop app; the free tier limits per-session read calls and truncates bodies, while activating interceptors and editing rules require Pro. See the [MCP command source](https://github.com/httptoolkit/httptoolkit-server/blob/main/src/commands/mcp.ts) |
| [Reqable MCP Server](https://github.com/reqable/reqable-mcp-server) | Requires Reqable v3.2.0+; connects over stdio to test requests and inspect live or saved traffic | Free accounts are read-only for MCP while write operations require Premium; GitHub lists no standard license, so check terms before reusing the source |

## JavaScript and Web Reverse Engineering

> Runtime debugging, request-chain tracing, hooking, deobfuscation, WASM, protocol analysis, and local algorithm reproduction for JavaScript.

### General-Purpose MCP Servers

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[jshookmcp](https://github.com/vmoranv/jshookmcp)**<br><sub>MCP</sub> | Analyze web JavaScript, WASM, and network traffic with CDP and AST tools | <sub>2026-12-27</sub><br>[release-0.4.6](https://github.com/vmoranv/jshookmcp/releases/tag/release-0.4.6) | ![2,194 stars](https://img.shields.io/badge/%E2%98%85-2%2C194-f3c969?labelColor=30363d) |
| **[JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp)**<br><sub>MCP</sub> | Trace request parameters, cookies, and call chains in a live browser | <sub>2026-12-16</sub><br>[v5.0.0](https://github.com/zhizhuodemao/js-reverse-mcp/releases/tag/v5.0.0) | ![3,174 stars](https://img.shields.io/badge/%E2%98%85-3%2C174-f3c969?labelColor=30363d) |
| **[camoufox-reverse-mcp](https://github.com/WhiteNightShadow/camoufox-reverse-mcp)**<br><sub>Firefox / Camoufox MCP</sub> | Debug JavaScript in Firefox-based browsers with breakpoints, call stacks, and runtime inspection | <sub>2026-12-18</sub><br>[v1.14.1](https://github.com/WhiteNightShadow/camoufox-reverse-mcp/releases/tag/v1.14.1) | ![624 stars](https://img.shields.io/badge/%E2%98%85-624-f3c969?labelColor=30363d) |

> Gecko tracing in camoufox-reverse-mcp requires a custom browser. The project warns that enabling tracing temporarily disables the Firefox content sandbox. Use an isolated test environment.

### JavaScript Reverse Engineering Skills

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Stormbreaker](https://github.com/x64vbhv/stormbreaker)**<br><sub>Skill</sub> | Anti-obfuscation agent skill that recovers real logic by execution, coverage and differential proof instead of trusting decoy code. Authorized artifacts only. Works with Claude Code, Codex, Cursor, OpenCode, and other agents that read the SKILL.md format. Install: `npx skills add x64vbhv/stormbreaker`. MIT. | <sub>2026-12-28</sub> | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |
| **[hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill)**<br><sub>Skill</sub> | Go from traffic capture and source tracing to recovering JavaScript algorithms | <sub>2026-12-18</sub><br>[v3.20.0](https://github.com/WhiteNightShadow/hello_js_reverse_skill/releases/tag/v3.20.0) | ![1,481 stars](https://img.shields.io/badge/%E2%98%85-1%2C481-f3c969?labelColor=30363d) |
| **[js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill)**<br><sub>Skill</sub> | Expose browser encryption and decryption functions as callable APIs | <sub>2026-10-10</sub><br>[v2.2](https://github.com/Fausto-404/js-reverse-automation--skill/releases/tag/v2.2) | ![627 stars](https://img.shields.io/badge/%E2%98%85-627-f3c969?labelColor=30363d) |
| **[spider-king-skill](https://github.com/aoyunyang/spider-king-skill)**<br><sub>Web Protocol Skill</sub> | Trace dependencies across requests in HAR files and scripts, then check local results against recorded samples | <sub>2026-12-08</sub><br>[v8.0.0](https://github.com/aoyunyang/spider-king-skill/releases/tag/v8.0.0) | ![540 stars](https://img.shields.io/badge/%E2%98%85-540-f3c969?labelColor=30363d) |

### Custom Browsers and Engine-Level Analysis

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse)**<br><sub>Custom Browser / Agent</sub> | Trace JS, JSVMP, and WASM execution inside the Firefox engine | <sub>2026-12-27</sub><br>[v0.28.0](https://github.com/WhiteNightShadow/firefox-reverse/releases/tag/v0.28.0) | ![1,114 stars](https://img.shields.io/badge/%E2%98%85-1%2C114-f3c969?labelColor=30363d) |

## IDA Pro Ecosystem

> MCP servers, data-export tools, in-app AI plugins, and multi-instance analysis interfaces for IDA Pro.

> [IDA Pro MCP upstream](https://github.com/mrexodia/ida-pro-mcp#installation-gui) recommends the official Hex-Rays server and plans to deprecate its legacy GUI MCP plugin; users staying with the project are directed to `idalib-mcp`. The official server requires IDA 9.4+, idalib, and Python 3.11+. Check compatibility with older IDA versions against the specific release and installation method. [ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs#install) versions track IDA versions: v9.5.x requires the released IDA 9.5 runtime, rather than an older version or the 9.5 beta.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp)**<br><sub>IDA Plugin / MCP</sub> | Use the official Hex-Rays MCP to coordinate GUI and headless IDA analysis | <sub>2026-12-22</sub><br>[v20261222.0.1](https://github.com/HexRaysSA/ida-mcp/releases/tag/v20261222.0.1) | ![1,873 stars](https://img.shields.io/badge/%E2%98%85-1%2C873-f3c969?labelColor=30363d) |
| **[IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)**<br><sub>MCP / idalib</sub> | Decompile, query cross-references, and organize symbols through `idalib-mcp` | <sub>2026-12-02</sub><br>[1.4.0](https://github.com/mrexodia/ida-pro-mcp/releases/tag/1.4.0) | ![13,885 stars](https://img.shields.io/badge/%E2%98%85-13%2C885-f3c969?labelColor=30363d) |
| **[IDASQL](https://github.com/allthingsida/idasql)**<br><sub>IDA Plugin / CLI / HTTP / MCP</sub> | Query functions, types, and cross-references, and edit a live IDA database with SQL. See [companion skills](https://github.com/allthingsida/idasql-skills) | <sub>2026-12-22</sub><br>[v0.0.22](https://github.com/allthingsida/idasql/releases/tag/v0.0.22) | ![489 stars](https://img.shields.io/badge/%E2%98%85-489-f3c969?labelColor=30363d) |
| **[IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP)**<br><sub>IDA Plugin / Export Tool</sub> | Export IDA analysis in bulk for indexing by AI coding tools (GitHub lists no standard license) | <sub>2026-07-26</sub> | ![2,102 stars](https://img.shields.io/badge/%E2%98%85-2%2C102-f3c969?labelColor=30363d) |
| **[Gepetto](https://github.com/JusticeRage/Gepetto)**<br><sub>IDA AI Plugin</sub> | Use local or cloud models inside IDA to explain functions and suggest names | <sub>2026-08-15</sub><br>[v1.5.1](https://github.com/JusticeRage/Gepetto/releases/tag/v1.5.1) | ![3,503 stars](https://img.shields.io/badge/%E2%98%85-3%2C503-f3c969?labelColor=30363d) |
| **[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs)**<br><sub>MCP</sub> | Run headless IDA analysis on servers and in automated pipelines | <sub>2026-12-14</sub><br>[v9.5.4](https://github.com/blacktop/ida-mcp-rs/releases/tag/v9.5.4) | ![935 stars](https://img.shields.io/badge/%E2%98%85-935-f3c969?labelColor=30363d) |
| **[ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp)**<br><sub>IDA Plugin / MCP</sub> | Analyze multiple binaries in parallel and compare functions through one endpoint | <sub>2026-12-12</sub> | ![482 stars](https://img.shields.io/badge/%E2%98%85-482-f3c969?labelColor=30363d) |

> IDASQL requires IDA Pro 9.2–9.5 and a matching build; headless mode uses idalib, and pseudocode features require the Hex-Rays decompiler. Its SQL virtual tables operate directly on the current IDA database, with changes reflected immediately in IDA.

## Ghidra Ecosystem

> GhidrAssist calls models inside Ghidra, while GhidrAssistMCP exposes analysis tools to external clients. You can use them together.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra MCP Server](https://github.com/bethington/ghidra-mcp)**<br><sub>Ghidra Plugin / MCP</sub> | Run batch analysis and inspect P-code or debugger data in GUI or headless mode | <sub>2026-12-27</sub><br>[v7.3.0](https://github.com/bethington/ghidra-mcp/releases/tag/v7.3.0) | ![6,587 stars](https://img.shields.io/badge/%E2%98%85-6%2C587-f3c969?labelColor=30363d) |
| **[auto-re-agent](https://github.com/Dryxio/reagent)**<br><sub>Agent / Ghidra Backend</sub> | Reconstruct C/C++ functions from decompilation and verify them with build tests | <sub>2026-09-09</sub><br>[v0.4.0](https://github.com/Dryxio/reagent/releases/tag/v0.4.0) | ![2,513 stars](https://img.shields.io/badge/%E2%98%85-2%2C513-f3c969?labelColor=30363d) |
| **[reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant)**<br><sub>Ghidra Plugin / MCP</sub> | Inspect Ghidra decompilation and organize data types and comments through MCP | <sub>2026-12-22</sub><br>[v7.3.2](https://github.com/cyberkaida/reverse-engineering-assistant/releases/tag/v7.3.2) | ![1,031 stars](https://img.shields.io/badge/%E2%98%85-1%2C031-f3c969?labelColor=30363d) |
| **[GhidrAssist](https://github.com/symgraph/GhidrAssist)**<br><sub>Ghidra AI Plugin</sub> | Use local or cloud models in Ghidra 11.0+ to explain functions and query the program's semantic graph | <sub>2026-12-12</sub><br>[2.3.0](https://github.com/symgraph/GhidrAssist/releases/tag/2.3.0) | ![796 stars](https://img.shields.io/badge/%E2%98%85-796-f3c969?labelColor=30363d) |
| **[GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP)**<br><sub>Native Ghidra Extension / MCP</sub> | Run live analysis and agent tool calls through an in-process Ghidra server | <sub>2026-12-26</sub><br>[3.4.0](https://github.com/symgraph/GhidrAssistMCP/releases/tag/3.4.0) | ![833 stars](https://img.shields.io/badge/%E2%98%85-833-f3c969?labelColor=30363d) |
| **[ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc)**<br><sub>Ghidra / CLI / Skill</sub> | Reuse a persistent Ghidra session and return structured results to coding agents through a CLI | <sub>2026-12-24</sub><br>[v0.3.0](https://github.com/cellebrite-labs/ghidra-rpc/releases/tag/v0.3.0) | ![410 stars](https://img.shields.io/badge/%E2%98%85-410-f3c969?labelColor=30363d) |
| **[PyGhidra-MCP](https://github.com/clearbluejar/pyghidra-mcp)**<br><sub>CLI / MCP</sub> | Script headless PyGhidra analysis or share the state of a GUI session | <sub>2026-12-24</sub><br>[v0.3.0](https://github.com/clearbluejar/pyghidra-mcp/releases/tag/v0.3.0) | ![480 stars](https://img.shields.io/badge/%E2%98%85-480-f3c969?labelColor=30363d) |
| **[OGhidra](https://github.com/llnl/OGhidra)**<br><sub>Ghidra Plugin / Agent</sub> | Query Ghidra analysis in natural language and build knowledge graphs | <sub>2026-12-08</sub> | ![477 stars](https://img.shields.io/badge/%E2%98%85-477-f3c969?labelColor=30363d) |

> The ghidra-rpc README specifies the MIT license. The repository root has no separate license file.

## Binary and Native Reverse Engineering

> radare2, Binary Ninja, dynamic debuggers, memory-analysis tools, and cross-tool reverse engineering agents.

### radare2 Ecosystem

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Radare2 MCP Server](https://github.com/radareorg/radare2-mcp)**<br><sub>radare2 Plugin / MCP</sub> | Connect local or remote radare2 sessions to agents for headless or read-only analysis | <sub>2026-12-09</sub><br>[1.9.0](https://github.com/radareorg/radare2-mcp/releases/tag/1.9.0) | ![402 stars](https://img.shields.io/badge/%E2%98%85-402-f3c969?labelColor=30363d) |
| **[r2ai](https://github.com/radareorg/r2ai)**<br><sub>radare2 AI Plugin</sub> | Explain, name, and decompile functions in radare2 with local or remote models | <sub>2026-12-27</sub><br>[1.5.4](https://github.com/radareorg/r2ai/releases/tag/1.5.4) | ![560 stars](https://img.shields.io/badge/%E2%98%85-560-f3c969?labelColor=30363d) |

### Binary Ninja Ecosystem

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[bn](https://github.com/banteg/bn)**<br><sub>Binary Ninja Plugin / CLI / Skill</sub> | Query a database open in the Binary Ninja GUI, preview edits, and verify changes from the CLI (works with a Personal license) | <sub>2026-11-17</sub><br>[v0.16.0](https://github.com/banteg/bn/releases/tag/v0.16.0) | ![225 stars](https://img.shields.io/badge/%E2%98%85-225-f3c969?labelColor=30363d) |

### Python Reverse Engineering and Deobfuscation

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[de4py](https://github.com/Fadi002/de4py)**<br><sub>Python Deobfuscator / AI</sub> | Inspect obfuscated or packed Python code with behavior monitoring and Ollama | <sub>2026-12-03</sub><br>[v3.3.2-stable](https://github.com/Fadi002/de4py/releases/tag/v3.3.2-stable) | ![1,021 stars](https://img.shields.io/badge/%E2%98%85-1%2C021-f3c969?labelColor=30363d) |

### .NET and Binary Diffing

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[DecompilerServer](https://github.com/pardeike/DecompilerServer)**<br><sub>MCP / Skill</sub> | Compare structure and methods across .NET assemblies, including Unity code (requires .NET 10) | <sub>2026-11-22</sub><br>[v1.5.0](https://github.com/pardeike/DecompilerServer/releases/tag/v1.5.0) | ![139 stars](https://img.shields.io/badge/%E2%98%85-139-f3c969?labelColor=30363d) |

### Dynamic Debugging and Memory Analysis

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge)**<br><sub>Cheat Engine Bridge / MCP</sub> | Scan process memory, follow pointer chains, and recover structures in Cheat Engine | <sub>2026-08-14</sub> | ![1,941 stars](https://img.shields.io/badge/%E2%98%85-1%2C941-f3c969?labelColor=30363d) |
| **[x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server)**<br><sub>Native x64dbg Plugin / MCP</sub> | Connect to x64dbg or x32dbg with a native Zig plugin that requires no Python or .NET runtime | <sub>2026-11-25</sub><br>[v1.9](https://github.com/duty1g/x64dbg-mcp-server/releases/tag/v1.9) | ![3,050 stars](https://img.shields.io/badge/%E2%98%85-3%2C050-f3c969?labelColor=30363d) |
| **[x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp)**<br><sub>x64dbg Plugin / MCP</sub> | Control breakpoints and inspect registers and memory in x64dbg or x32dbg | <sub>2026-10-28</sub><br>[v1.0.12](https://github.com/SetsunaYukiOvO/x64dbg-mcp/releases/tag/v1.0.12) | ![566 stars](https://img.shields.io/badge/%E2%98%85-566-f3c969?labelColor=30363d) |

### Other Reverse Engineering Integrations

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Rikugan](https://github.com/buzzer-re/Rikugan)**<br><sub>Agent / Plugin</sub> | Carry out multi-turn analysis inside IDA or Binary Ninja | <sub>2026-12-23</sub><br>[v2.1.0](https://github.com/buzzer-re/Rikugan/releases/tag/v2.1.0) | ![720 stars](https://img.shields.io/badge/%E2%98%85-720-f3c969?labelColor=30363d) |

## General Agents, Platforms, and Knowledge Bases

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-skill](https://github.com/zhaoxuya520/reverse-skill)**<br><sub>Skill / Router</sub> | Route authorized security research tasks across tools and produce reports | <sub>2026-11-14</sub><br>[v1.0.1](https://github.com/zhaoxuya520/reverse-skill/releases/tag/v1.0.1) | ![46,954 stars](https://img.shields.io/badge/%E2%98%85-46%2C954-f3c969?labelColor=30363d) |
| **[REA](https://github.com/morluto/rea)**<br><sub>Agent / CLI / MCP / Skill</sub> | Investigate native, Electron, or .NET apps locally, record evidence, and compare releases | <sub>2026-12-28</sub><br>[rea-agents-7.2.0](https://github.com/morluto/rea/releases/tag/rea-agents-7.2.0) | ![513,263 stars](https://img.shields.io/badge/%E2%98%85-513%2C263-f3c969?labelColor=30363d) |
| **[Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP)**<br><sub>MCP Platform</sub> | Combine radare2, YARA, Volatility, and other tools for analysis and forensics reports | <sub>2026-12-24</sub><br>[v3.3.0](https://github.com/sjkim1127/Reversecore_MCP/releases/tag/v3.3.0) | ![234 stars](https://img.shields.io/badge/%E2%98%85-234-f3c969?labelColor=30363d) |

## Android and iOS Security Analysis

> APK decompilation, API extraction, dynamic instrumentation, device management, traffic analysis, and mobile security knowledge bases.

### Android Static Analysis and Decompilation

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill)**<br><sub>Skill</sub> | Find Retrofit and OkHttp endpoints and call chains in Android apps | <sub>2026-12-15</sub><br>[v1.9.1](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/releases/tag/v1.9.1) | ![8,996 stars](https://img.shields.io/badge/%E2%98%85-8%2C996-f3c969?labelColor=30363d) |
| **[jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp)**<br><sub>JVM / MCP</sub> | Read APK/DEX source, resources, and cross-references in headless JADX | <sub>2026-12-23</sub><br>[v0.9.0](https://github.com/1013503897/jadx-headless-mcp/releases/tag/v0.9.0) | ![218 stars](https://img.shields.io/badge/%E2%98%85-218-f3c969?labelColor=30363d) |
| **[JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp)**<br><sub>JADX Plugin / MCP</sub> | Review APK code with live analysis context from the JADX interface | <sub>2026-12-01</sub><br>[v6.5.0](https://github.com/zinja-coder/jadx-ai-mcp/releases/tag/v6.5.0) | ![3,124 stars](https://img.shields.io/badge/%E2%98%85-3%2C124-f3c969?labelColor=30363d) |
| **[SOMCP](https://github.com/bilieebiliee1-design/SOMCP)**<br><sub>Native SO / MCP</sub> | Inspect native SO files, ELF structures, and disassembly on Android devices | <sub>2026-12-09</sub><br>[v1.0.23](https://github.com/bilieebiliee1-design/SOMCP/releases/tag/v1.0.23) | ![230 stars](https://img.shields.io/badge/%E2%98%85-230-f3c969?labelColor=30363d) |

### Dynamic Instrumentation and Device Control

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[FIRERPA](https://github.com/firerpa/lamda)**<br><sub>Android Platform / MCP / Agent</sub> | Manage Android devices remotely with UI automation, traffic inspection, and Frida | <sub>2026-12-06</sub><br>[v10.15](https://github.com/firerpa/lamda/releases/tag/v10.15) | ![8,849 stars](https://img.shields.io/badge/%E2%98%85-8%2C849-f3c969?labelColor=30363d) |
| **[iOS MCP](https://github.com/witchan/ios-mcp)**<br><sub>MCP</sub> | Manage apps, files, logs, and input on jailbroken iOS devices | <sub>2026-09-27</sub><br>[v1.2.8](https://github.com/witchan/ios-mcp/releases/tag/v1.2.8) | ![729 stars](https://img.shields.io/badge/%E2%98%85-729-f3c969?labelColor=30363d) |

## Browser Automation, Traffic, and Protocol Analysis

> Manage browser sessions, analyze HTTP traffic, inspect packet captures offline, and infer USB device protocols.

### Browser Automation

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)**<br><sub>Agent / CLI</sub> | Generate Python, JS, or TS API clients from browser traffic or HAR files | <sub>2026-12-28</sub><br>[v0.19.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0) | ![14,257 stars](https://img.shields.io/badge/%E2%98%85-14%2C257-f3c969?labelColor=30363d) |
| **[Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp)**<br><sub>MCP</sub> | Automate browser tasks with isolated sessions and per-session proxy settings | <sub>2026-12-19</sub><br>[v2.8.1](https://github.com/whit3rabbit/camoufox-mcp/releases/tag/v2.8.1) | ![61 stars](https://img.shields.io/badge/%E2%98%85-61-f3c969?labelColor=30363d) |

### HTTP Proxies and Analysis Workstations

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp)**<br><sub>mitmproxy / MCP</sub> | Search, inspect, and replay HTTP(S) traffic in mitmproxy through MCP | <sub>2026-11-06</sub><br>[v0.8.0](https://github.com/snapspecter/mitmproxy-mcp/releases/tag/v0.8.0) | ![151 stars](https://img.shields.io/badge/%E2%98%85-151-f3c969?labelColor=30363d) |
| **[CipherBridge](https://github.com/CuriousLearnerDev/CipherBridge)**<br><sub>Desktop Workstation / AI Agent</sub> | Bridge encrypted app or web traffic into Burp for analysis | <sub>2026-11-15</sub><br>[5.0](https://github.com/CuriousLearnerDev/CipherBridge/releases/tag/5.0) | ![485 stars](https://img.shields.io/badge/%E2%98%85-485-f3c969?labelColor=30363d) |
| **[Anything Analyzer](https://github.com/Mouseww/anything-analyzer)**<br><sub>Desktop Workstation</sub> | Analyze protocols with a browser, proxy, and hooks in one desktop workstation | <sub>2026-12-11</sub><br>[v3.7.2](https://github.com/Mouseww/anything-analyzer/releases/tag/v3.7.2) | ![4,014 stars](https://img.shields.io/badge/%E2%98%85-4%2C014-f3c969?labelColor=30363d) |

### Packet Captures and Device Protocols

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP)**<br><sub>tshark / MCP</sub> | Use tshark to inspect conversations, protocol fields, and statistics in PCAP and PCAPNG captures | <sub>2026-12-19</sub><br>[v4.1.0](https://github.com/bx33661/Wireshark-MCP/releases/tag/v4.1.0) | ![455 stars](https://img.shields.io/badge/%E2%98%85-455-f3c969?labelColor=30363d) |
| **[usb-rea](https://github.com/emirmrkaljevic/usb-rea)**<br><sub>MCP / CLI</sub> | Infer device protocols from labeled USB captures and generate a report with frame references and a draft PyUSB driver (alpha) | <sub>2026-12-27</sub><br>[v0.7.30](https://github.com/emirmrkaljevic/usb-rea/releases/tag/v0.7.30) | ![1,733 stars](https://img.shields.io/badge/%E2%98%85-1%2C733-f3c969?labelColor=30363d) |

> The [usb-rea validation notes](https://github.com/emirmrkaljevic/usb-rea/blob/main/docs/VALIDATION.md) cover simulated devices and selected real captures. Devices with identical USB IDs can use different protocols. Review generated drivers before use on hardware.

## Foundational Reverse Engineering Tools (Non-AI)

> These foundational tools cover decompilation, debugging, instrumentation, symbolic execution, traffic analysis, and JavaScript runtimes. See each ecosystem section for AI integrations.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)**<br><sub>Decompiler / Analysis Framework</sub> | Decompile native binaries, recover types, and run headless scripts across platforms | <sub>2026-12-23</sub><br>[Ghidra_12.2_build](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build) | ![104,202 stars](https://img.shields.io/badge/%E2%98%85-104%2C202-f3c969?labelColor=30363d) |
| **[jadx](https://github.com/skylot/jadx)**<br><sub>Android Decompiler</sub> | Decompile APK/DEX to Java and inspect cross-references and resources | <sub>2026-12-27</sub><br>[v1.5.7](https://github.com/skylot/jadx/releases/tag/v1.5.7) | ![52,497 stars](https://img.shields.io/badge/%E2%98%85-52%2C497-f3c969?labelColor=30363d) |
| **[Apktool](https://github.com/iBotPeaches/Apktool)**<br><sub>APK Decoding / Rebuild Tool</sub> | Decode APK resources and Smali, then rebuild after inspection or edits | <sub>2026-12-23</sub><br>[v3.0.3](https://github.com/iBotPeaches/Apktool/releases/tag/v3.0.3) | ![27,730 stars](https://img.shields.io/badge/%E2%98%85-27%2C730-f3c969?labelColor=30363d) |
| **[Frida](https://github.com/frida/frida)**<br><sub>Dynamic Instrumentation Toolkit</sub> | Observe runtime behavior, trace functions, and run instrumentation scripts | <sub>2026-12-23</sub><br>[17.32.3](https://github.com/frida/frida/releases/tag/17.32.3) | ![23,358 stars](https://img.shields.io/badge/%E2%98%85-23%2C358-f3c969?labelColor=30363d) |
| **[ILSpy](https://github.com/icsharpcode/ILSpy)**<br><sub>.NET Decompiler</sub> | Browse .NET types and metadata and decompile methods to C# | <sub>2026-12-28</sub><br>[v11.3](https://github.com/icsharpcode/ILSpy/releases/tag/v11.3) | ![27,428 stars](https://img.shields.io/badge/%E2%98%85-27%2C428-f3c969?labelColor=30363d) |
| **[radare2](https://github.com/radareorg/radare2)**<br><sub>CLI / Analysis Framework</sub> | Disassemble, debug, and script binary analysis from the terminal | <sub>2026-12-27</sub><br>[6.2.6](https://github.com/radareorg/radare2/releases/tag/6.2.6) | ![25,747 stars](https://img.shields.io/badge/%E2%98%85-25%2C747-f3c969?labelColor=30363d) |
| **[x64dbg](https://github.com/x64dbg/x64dbg)**<br><sub>Windows Debugger</sub> | Debug Windows x64/x86 programs with breakpoints, register views, and memory inspection | <sub>2026-12-05</sub><br>[2026.05.27](https://github.com/x64dbg/x64dbg/releases/tag/2026.05.27) | ![50,723 stars](https://img.shields.io/badge/%E2%98%85-50%2C723-f3c969?labelColor=30363d) |
| **[angr](https://github.com/angr/angr)**<br><sub>Binary Analysis / Symbolic Execution Framework</sub> | Recover control flow and use symbolic execution to explore paths and solve constraints | <sub>2026-12-27</sub> | ![9,571 stars](https://img.shields.io/badge/%E2%98%85-9%2C571-f3c969?labelColor=30363d) |
| **[mitmproxy](https://github.com/mitmproxy/mitmproxy)**<br><sub>HTTP/HTTPS Proxy</sub> | Inspect or replay HTTP(S) requests interactively and extend the proxy with Python | <sub>2026-12-28</sub><br>[v12.3.2](https://github.com/mitmproxy/mitmproxy/releases/tag/v12.3.2) | ![48,156 stars](https://img.shields.io/badge/%E2%98%85-48%2C156-f3c969?labelColor=30363d) |
| **[Rizin](https://github.com/rizinorg/rizin)**<br><sub>CLI / Analysis Framework</sub> | Disassemble, debug, and integrate scripts in a CLI framework forked from radare2 | <sub>2026-12-27</sub><br>[v0.9.1](https://github.com/rizinorg/rizin/releases/tag/v0.9.1) | ![4,371 stars](https://img.shields.io/badge/%E2%98%85-4%2C371-f3c969?labelColor=30363d) |
| **[ruyijs](https://github.com/cutetailbud/ruyijs)**<br><sub>Python / Firefox Runtime</sub> | Run and compare JavaScript samples in the Firefox engine from Python (AGPL-3.0, commercial license available) | <sub>2026-12-26</sub><br>[v0.4.6](https://github.com/cutetailbud/ruyijs/releases/tag/v0.4.6) | ![1,851 stars](https://img.shields.io/badge/%E2%98%85-1%2C851-f3c969?labelColor=30363d) |
| **[wxapkg](https://github.com/wux1an/wxapkg)**<br><sub>Desktop Tool</sub> | Scan, decrypt, and unpack WeChat Mini Program `.wxapkg` files | <sub>2026-04-28</sub><br>[v2.0.0](https://github.com/wux1an/wxapkg/releases/tag/v2.0.0) | ![4,527 stars](https://img.shields.io/badge/%E2%98%85-4%2C527-f3c969?labelColor=30363d) |
| **[zhong-wechat-wmpf-debugger](https://github.com/netz888/zhong-wechat-wmpf-debugger)**<br><sub>Debugging Tool</sub> | Use F12 debugging and DevTools with WeChat Mini Programs on Windows | <sub>2026-07-18</sub><br>[v1.3.0](https://github.com/netz888/zhong-wechat-wmpf-debugger/releases/tag/v1.3.0) | ![141 stars](https://img.shields.io/badge/%E2%98%85-141-f3c969?labelColor=30363d) |

## Watchlist

> These projects warrant further review of maintenance, compatibility, scope of use, or overlap with existing tools. Check platform requirements and validation results before trying them.

[Agents, Analysis Engines, and Workstations](#agents-analysis-engines-and-workstations) · [Plugins, Debuggers, and Type Recovery](#plugins-debuggers-and-type-recovery) · [Mobile Apps and Devices](#mobile-apps-and-devices) · [Traffic and Device Protocols](#traffic-and-device-protocols) · [Analysis Skills and Verification](#analysis-skills-and-verification)

### Agents, Analysis Engines, and Workstations

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[zword](https://github.com/sai2fast/zword)**<br><sub>Rust Analysis Engine / CLI / MCP</sub> | Analyze executables and firmware locally and return functions, cross-references, and pseudocode to agents | <sub>2026-12-26</sub><br>[v0.2.6](https://github.com/sai2fast/zword/releases/tag/v0.2.6) | ![7,003 stars](https://img.shields.io/badge/%E2%98%85-7%2C003-f3c969?labelColor=30363d) |
| **[Eleven](https://github.com/Zfinix/eleven)**<br><sub>Desktop Workstation / ACP</sub> | Review an agent's findings and proposed edits over the Agent Client Protocol (ACP) and compare builds by function | <sub>2026-12-28</sub><br>[v0.1.16](https://github.com/Zfinix/eleven/releases/tag/v0.1.16) | ![1,106 stars](https://img.shields.io/badge/%E2%98%85-1%2C106-f3c969?labelColor=30363d) |
| **[Seep-Reverse-Lab](https://github.com/angusdevgo/Seep-Reverse-Lab)**<br><sub>Workstation / MCP / Skill</sub> | Orchestrate Android and native analysis while recording findings and authorization scope | <sub>2026-12-22</sub><br>[v1.15.0](https://github.com/angusdevgo/Seep-Reverse-Lab/releases/tag/v1.15.0) | ![3,008 stars](https://img.shields.io/badge/%E2%98%85-3%2C008-f3c969?labelColor=30363d) |
| **[Binfera](https://github.com/Karib0u/binfera)**<br><sub>Desktop Workstation / Web / CLI / MCP</sub> | Inspect PE, ELF, or Mach-O locally and review capa matches and version diffs | <sub>2026-12-17</sub><br>[v1.2.0](https://github.com/Karib0u/binfera/releases/tag/v1.2.0) | ![32 stars](https://img.shields.io/badge/%E2%98%85-32-f3c969?labelColor=30363d) |
| **[borer](https://github.com/borer-lol/borer)**<br><sub>Desktop Workstation / CLI / MCP</sub> | Decompile and emulate functions across architectures in Rust (MCP support is evolving) | <sub>2026-12-28</sub><br>[v0.3.6](https://github.com/borer-lol/borer/releases/tag/v0.3.6) | ![62 stars](https://img.shields.io/badge/%E2%98%85-62-f3c969?labelColor=30363d) |
| **[ReverseAI](https://github.com/dagoSte/reverseai)**<br><sub>CLI / MCP</sub> | Inspect binaries, APKs, or JS packages offline and trace findings to file bytes | <sub>2026-11-11</sub><br>[v0.9.0](https://github.com/dagoSte/reverseai/releases/tag/v0.9.0) | ![19 stars](https://img.shields.io/badge/%E2%98%85-19-f3c969?labelColor=30363d) |
| **[Marrow](https://github.com/utabk/marrow)**<br><sub>Desktop Workstation / MCP Client</sub> | Browse REA pseudocode and call graphs in a shared AI session (docs use a separate REA 6.8 install) | <sub>2026-11-04</sub><br>[v0.1.2](https://github.com/utabk/marrow/releases/tag/v0.1.2) | ![17 stars](https://img.shields.io/badge/%E2%98%85-17-f3c969?labelColor=30363d) |

### Plugins, Debuggers, and Type Recovery

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[GhidraGPT](https://github.com/weirdmachine64/GhidraGPT)**<br><sub>Ghidra AI Plugin</sub> | Chat with multiple model providers in Ghidra to explain functions and name symbols | <sub>2026-07-22</sub><br>[v1.4.0](https://github.com/weirdmachine64/GhidraGPT/releases/tag/v1.4.0) | ![863 stars](https://img.shields.io/badge/%E2%98%85-863-f3c969?labelColor=30363d) |
| **[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)**<br><sub>Ghidra Plugin / MCP</sub> | Expose Ghidra decompilation and function information to AI clients | <sub>2026-10-10</sub><br>[2.0](https://github.com/LaurieWired/GhidraMCP/releases/tag/2.0) | ![12,415 stars](https://img.shields.io/badge/%E2%98%85-12%2C415-f3c969?labelColor=30363d) |
| **[TypePatchLLM](https://github.com/Elfonie/TypePatchLLM)**<br><sub>Local Model / Ghidra / MCP</sub> | Infer types, pointers, and structure layouts with a local model and review the results in Ghidra | <sub>2026-12-14</sub><br>[v2.1.0](https://github.com/Elfonie/TypePatchLLM/releases/tag/v2.1.0) | ![223 stars](https://img.shields.io/badge/%E2%98%85-223-f3c969?labelColor=30363d) |
| **[IDAssist](https://github.com/symgraph/IDAssist)**<br><sub>IDA AI Plugin / MCP Client</sub> | Use semantic search and agent tooling inside IDA | <sub>2026-12-04</sub><br>[2.4.0](https://github.com/symgraph/IDAssist/releases/tag/2.4.0) | ![926 stars](https://img.shields.io/badge/%E2%98%85-926-f3c969?labelColor=30363d) |
| **[Diaphora MCP](https://github.com/xTeardx/diaphora-mcp)**<br><sub>IDA / Diaphora / MCP</sub> | Compare IDA databases, match functions, and inspect call-graph changes | <sub>2026-12-10</sub><br>[v3.0.1](https://github.com/xTeardx/diaphora-mcp/releases/tag/v3.0.1) | ![21 stars](https://img.shields.io/badge/%E2%98%85-21-f3c969?labelColor=30363d) |
| **[ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp)**<br><sub>.NET Decompiler / MCP</sub> | Find types and decompile methods in managed `.dll` and `.exe` files with ILSpy | <sub>2026-08-10</sub><br>[v1.0.3](https://github.com/bivex/ILSpy-Mcp/releases/tag/v1.0.3) | ![85 stars](https://img.shields.io/badge/%E2%98%85-85-f3c969?labelColor=30363d) |
| **[WinDbg MCP (third-party)](https://github.com/memoryforensics1/windbg-mcp)**<br><sub>WinDbg / MCP</sub> | Connect MCP clients to WinDbg kernel and user-mode debugging, including DbgEng and TTD | <sub>2026-10-07</sub> | ![50 stars](https://img.shields.io/badge/%E2%98%85-50-f3c969?labelColor=30363d) |

### Mobile Apps and Devices

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[ReArk](https://github.com/lkimuk/ReArk)**<br><sub>Desktop Workstation / Agent</sub> | Inspect HarmonyOS, Android, and iOS packages and devices from one workbench | <sub>2026-12-08</sub><br>[v1.3.0](https://github.com/lkimuk/ReArk/releases/tag/v1.3.0) | ![1,086 stars](https://img.shields.io/badge/%E2%98%85-1%2C086-f3c969?labelColor=30363d) |
| **[DexDec](https://github.com/asLody/dexdec)**<br><sub>Decompiler / MCP / Desktop Workstation</sub> | Decompile APK/DEX to Java or Kotlin on demand and share GUI context with AI | <sub>2026-08-25</sub><br>[v1.0.2](https://github.com/asLody/dexdec/releases/tag/v1.0.2) | ![150 stars](https://img.shields.io/badge/%E2%98%85-150-f3c969?labelColor=30363d) |
| **[apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server)**<br><sub>Apktool / MCP</sub> | Decode and rebuild APKs with MCP access to manifests, resources, and Smali (note open [path traversal security issue #17](https://github.com/zinja-coder/apktool-mcp-server/issues/17)) | <sub>2026-07-02</sub><br>[V3.0.2](https://github.com/zinja-coder/apktool-mcp-server/releases/tag/V3.0.2) | ![727 stars](https://img.shields.io/badge/%E2%98%85-727-f3c969?labelColor=30363d) |
| **[VortexDBG](https://github.com/carlosadrianosj/VortexDBG)**<br><sub>Android Emulator / MCP</sub> | Emulate Android native libraries and DEX/Java together off-device and inspect JNI calls | <sub>2026-07-16</sub> | ![14 stars](https://img.shields.io/badge/%E2%98%85-14-f3c969?labelColor=30363d) |
| **[droidsaw](https://github.com/droidsaw/droidsaw)**<br><sub>Android Decompiler / MCP</sub> | Inspect DEX, Hermes, and code paths across the React Native JS/Java bridge | <sub>2026-06-11</sub> | ![43 stars](https://img.shields.io/badge/%E2%98%85-43-f3c969?labelColor=30363d) |
| **[frida-analykit](https://github.com/ZSA233/frida-analykit)**<br><sub>Frida Toolkit / MCP</sub> | Hook and inspect Android apps at runtime with Frida version management (v2.1.4 pins `frida>=16.5.9,<18`) | <sub>2026-05-16</sub><br>[v2.1.4](https://github.com/ZSA233/frida-analykit/releases/tag/v2.1.4) | ![159 stars](https://img.shields.io/badge/%E2%98%85-159-f3c969?labelColor=30363d) |
| **[Cerberus RE](https://github.com/OwenPawling/cerberus-re-skill)**<br><sub>Skill / CLI / MCP</sub> | Correlate static and runtime evidence for Apple binaries (runtime analysis requires macOS) | <sub>2026-08-30</sub> | ![228 stars](https://img.shields.io/badge/%E2%98%85-228-f3c969?labelColor=30363d) |
| **[Vesper](https://github.com/Wtrwx/vesper)**<br><sub>iOS / MCP / Skill</sub> | Correlate static and runtime evidence for iOS apps using SSH, Frida, or IDA as needed | <sub>2026-10-25</sub> | ![97 stars](https://img.shields.io/badge/%E2%98%85-97-f3c969?labelColor=30363d) |

### Traffic and Device Protocols

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Charles MCP Server](https://github.com/heizaheiza/Charles-mcp)**<br><sub>MCP</sub> | Query live Charles Proxy traffic and recorded sessions from AI clients | <sub>2026-06-23</sub><br>[v3.0.3](https://github.com/heizaheiza/Charles-mcp/releases/tag/v3.0.3) | ![338 stars](https://img.shields.io/badge/%E2%98%85-338-f3c969?labelColor=30363d) |
| **[CAN bus reverse engineering skills](https://github.com/CSS-Electronics/can-bus-reverse-engineering-skills)**<br><sub>CAN Bus / Skill</sub> | Infer signal meanings, scales, and offsets from CAN logs and write DBC decoding rules (examples use CANsub) | <sub>2026-12-18</sub> | ![273 stars](https://img.shields.io/badge/%E2%98%85-273-f3c969?labelColor=30363d) |

### Analysis Skills and Verification

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[leanrea](https://github.com/aicodeking/leanrea)**<br><sub>Skill</sub> | Triage Electron, native, or .NET programs with local CLI tools | <sub>2026-10-17</sub> | ![5,623 stars](https://img.shields.io/badge/%E2%98%85-5%2C623-f3c969?labelColor=30363d) |
| **[Reverify](https://github.com/2akouwu/reverify)**<br><sub>MCP / CLI / Verification Layer</sub> | Verify AI binary analysis claims against bytes, instructions, and behavior | <sub>2026-09-07</sub><br>[v0.11.0](https://github.com/2akouwu/reverify/releases/tag/v0.11.0) | ![1,373 stars](https://img.shields.io/badge/%E2%98%85-1%2C373-f3c969?labelColor=30363d) |
| **[Traceglass](https://github.com/arhanali003/traceglass)**<br><sub>Skill</sub> | Trace feature entry points and outputs, compare builds, and report source locations (beta) | <sub>2026-11-06</sub><br>[v0.2.0b1](https://github.com/arhanali003/traceglass/releases/tag/v0.2.0b1) | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |

## Resources and Verification Examples

| Resource | Purpose |
| --- | --- |
| [awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | AI reversing project discovery; ratings use README and installation checks, not source-security or task validation |
| [awesome-reverse-engineering](https://github.com/morluto/awesome-reverse-engineering) | General reversing tools and learning resources curated by the REA authors |
| [awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | Find existing open-source implementations by product or protocol. The index also includes projects developed without AI. |
| [Awesome REA (AIshihzong)](https://github.com/AIshihzong/awesome-reverse-engineer-anything) | AI reverse-engineering and rebuild cases, each tagged by whether its sources show REA was actually used, with an index by the replaced application and a summary of controlled REA comparisons; tags follow cited sources, not reproductions |
| [REA workflows](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/references/evidence-workflows.md) | REA companion references for evidence organization, version comparison, and reconstruction |
| [DX-Ball reconstruction case](https://github.com/N0zoM1z0/dx-ball) | Pinned compiler and differential checks against the original; still relies on original assets and some CRT objects, with behavior left to validate |
| [Reversed with AI](https://reversedwithai.com/) | Catalog of AI-assisted reverse engineering projects; links to original sources and records targets, models, and tools where reported. Outcomes are reported by project authors, not independently reproduced by this list. |
| [AgentRE-Bench](https://github.com/agentrebench/AgentRE-Bench) | Compare an agent's static analysis of ELF and PE files against ground truth under a fixed tool-call budget |

## Evaluation Criteria

| Criterion | What to Check |
| --- | --- |
| Tool type | Whether it is an MCP server, skill, plugin, agent, desktop application, or knowledge base; skills provide methods, while the other types connect to or operate tools |
| Analysis capabilities | Static analysis, dynamic analysis, traffic analysis, device control, browser automation, code reconstruction, and report generation |
| Write operations | Whether it supports renaming, comments, breakpoints, hooking, device actions, or browser state changes; back up analysis databases and test environments before use |
| Context usage | Support for on-demand loading, search, summaries, chunked reading, and minimal responses |
| Deliverables | Whether it preserves request and response samples, hook scripts, call chains, key code, environment dependencies, reproduction code, failure records, evidence, and reports |
| Deployment | Local desktop, headless service, Docker, virtual machine, jailbroken or rooted device, browser extension, or IDE plugin |
| Maintenance | Changes in recent default-branch commits, maintainer announcements, releases, issue responses, installation instructions, and version compatibility |
| Version boundaries | Capability differences among stable releases, prereleases, and default branches; compatibility and distinct capabilities of vendor and third-party interfaces |
| Validation evidence | CI coverage, real samples and devices, skipped or failed checks, independent reproduction, attempt counts, and model budgets; distinguish tool execution from task completion |
| Dependencies and costs | Upstream licenses, commercial software versions, hardware and device requirements, deployment and update costs, and data exposed through model calls or telemetry |

### Maintenance Reviews

The Updates column shows the UTC date of the latest commit on the default branch and links to the latest full release when available. Check the commit and maintainer announcements, since documentation changes also update this date.

After about 60 days without substantive changes, check releases and compatibility. After 120 days, compare alternatives. After 180 days, prioritize a review for watchlist placement or removal. For established plugins, foundational tools, and underrepresented ecosystems, weigh continued usability and distinctive capabilities.

For fast-growing projects, review source code, test samples, and independent results alongside star counts. When maintenance pauses or a repository becomes inaccessible, check for a move, a rename, or a successor.

Inclusion in this list does not guarantee a project's security, stability, or continued maintenance.

## Acceptable Use

Projects in this list are intended only for:

* Analysis of software and systems you own;
* Explicitly authorized security testing;
* Malware research;
* Digital forensics;
* Interoperability research;
* Education and training;
* CTF competitions;
* Defensive security research.

Do not use these tools to:

* Access other people's systems without authorization;
* Bypass access controls or paywalls;
* Steal accounts, credentials, cookies, or personal data;
* Abuse third-party services at scale;
* Disrupt websites, applications, or network services;
* Violate software licenses, laws, regulations, or platform rules.

Users are responsible for confirming the authorization scope for the target system and the legal requirements in their jurisdiction.

## Contributing

New AI-assisted reverse engineering projects are welcome.

A project should meet at least one of the following criteria:

* Provide an MCP server for reverse engineering;
* Provide a reusable reverse engineering skill;
* Integrate AI into reverse engineering software;
* Provide AI-assisted static or dynamic analysis;
* Provide an AI interface for browser, device, or traffic-capture tools;
* Provide a complete reverse engineering agent or workstation.

Include the GitHub repository, tool type, and one concrete use case. The scheduled update fills in the latest commit date, release, and star count.

```markdown
| **[Project Name](GitHub repository URL)**<br><sub>Tool Type</sub> | One sentence describing the use case | | |
```

You may also include:

* Supported platforms;
* Installation instructions;
* Supported AI clients;
* Whether commercial software is required;
* Whether root access or jailbreaking is required;
* License;
* Most recent maintenance date.

The following projects are generally not included:

* Projects without source code or documentation;
* Concept-only projects without a runnable implementation;
* Long-abandoned projects with no remaining value;
* Tools primarily intended for unauthorized attacks, account theft, or malicious bypasses;
* General automation projects with little connection to AI or reverse engineering.

## Star

If you find this list useful, please star or fork the repository, submit a pull request, or recommend new AI reverse engineering tools, MCP servers, skills, plugins, and agents.

## License

This list is available under the [MIT License](LICENSE).

Each project in the list has its own license. Review the relevant repository's license and usage documentation before use.
