<div align="center">

# Awesome AI Reverse Engineering

A curated list of AI-assisted reverse engineering tools, MCP servers, skills, and agents

[简体中文](README.md) | English

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

</div>

## About

Awesome AI Reverse Engineering collects AI-assisted reverse engineering tools for JavaScript and the Web, native binaries, Android and iOS, browser automation, and traffic analysis.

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
- [Browser Automation and Traffic Analysis](#browser-automation-and-traffic-analysis)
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
| Use an anti-detection browser environment | [Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp) |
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

### Binaries and Native Programs

| Need | Recommended Project |
| --- | --- |
| Connect radare2 to AI agents | [Radare2 MCP Server](https://github.com/radareorg/radare2-mcp) |
| Integrate AI with Binary Ninja 6.0 | [Binary Ninja built-in MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) |
| Investigate WinDbg dumps, user-mode targets, and kernel debugging | [Official WinDbg MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) |
| Perform dynamic debugging in x64dbg or x32dbg | [x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp) |
| Analyze process memory through Cheat Engine | [Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) |
| Compare multiple .NET assemblies and versions | [DecompilerServer](https://github.com/pardeike/DecompilerServer) (requires .NET 10) |
| Decompile .NET programs | [ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp) |
| Deobfuscate Python code with AI assistance | [de4py](https://github.com/Fadi002/de4py) |
| Automate binary analysis across multiple tools | [revula](https://github.com/president-xd/revula) |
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
| Perform dynamic Android instrumentation with Frida | [frida-analykit](https://github.com/ZSA233/frida-analykit) (v2.1.4; `frida>=16.5.9,<18`; validate the target device) |

### Traffic and Protocols

| Need | Recommended Project |
| --- | --- |
| Inspect, modify, and replay mitmproxy traffic | [mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp) |
| Use an all-in-one protocol analysis workstation | [Anything Analyzer](https://github.com/Mouseww/anything-analyzer) |

## Vendor Interfaces

| Interface | Capabilities and version requirements | Selection constraints |
| --- | --- | --- |
| [Binary Ninja built-in MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) | GUI MCP since 6.0, including Free; headless MCP uses stdio | The headless binary ships with Commercial and Ultimate on macOS/Linux. Native Windows packages do not yet include it; use the GUI interface or Linux/WSL |
| [Official WinDbg MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) | WinDbg 1.2610.1001.0+; connects to an active debugger session for dumps, live targets, and TTD | Officially supports VS Code Copilot and Copilot CLI. Check other clients' compatibility and MCP sampling protections separately. [Diagnostician](https://github.com/microsoft/win-dev-skills/tree/main/plugins/windbg) provides an investigation workflow; this is a separate implementation from the third-party WinDbg MCP on the watchlist |
| [JEB built-in MCP server](https://pnfsoftware.com/jeb/manual/mcp/) | GUI; headless `-c --mcp` since 5.41; APK analysis added in 5.47, DEX bytecode insertion and asynchronous scripts in 5.48 | Requires the respective JEB license. Compare third-party plugins for distinct capabilities. [Version history](https://pnfsoftware.com/jeb/changelog) |

## JavaScript and Web Reverse Engineering

> Runtime debugging, request-chain tracing, hooking, deobfuscation, WASM, protocol analysis, and local algorithm reproduction for JavaScript.

### General-Purpose MCP Servers

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[jshookmcp](https://github.com/vmoranv/jshookmcp)**<br><sub>MCP</sub> | Analyze web JavaScript, WASM, and network traffic with CDP and AST tools | <sub>2026-12-24</sub><br>[release-0.4.6](https://github.com/vmoranv/jshookmcp/releases/tag/release-0.4.6) | ![2,181 stars](https://img.shields.io/badge/%E2%98%85-2%2C181-f3c969?labelColor=30363d) |
| **[JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp)**<br><sub>MCP</sub> | Trace request parameters, cookies, and call chains in a live browser | <sub>2026-12-16</sub><br>[v5.0.0](https://github.com/zhizhuodemao/js-reverse-mcp/releases/tag/v5.0.0) | ![3,162 stars](https://img.shields.io/badge/%E2%98%85-3%2C162-f3c969?labelColor=30363d) |
| **[JSReverser-MCP](https://github.com/NoOne-hub/JSReverser-MCP)**<br><sub>MCP / Workflow</sub> | Capture browser runtime evidence and reproduce findings locally | <sub>2026-05-31</sub><br>[v2.0.4](https://github.com/NoOne-hub/JSReverser-MCP/releases/tag/v2.0.4) | ![1,073 stars](https://img.shields.io/badge/%E2%98%85-1%2C073-f3c969?labelColor=30363d) |

### JavaScript Reverse Engineering Skills

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill)**<br><sub>Skill</sub> | Go from traffic capture and source tracing to recovering JavaScript algorithms | <sub>2026-12-18</sub><br>[v3.20.0](https://github.com/WhiteNightShadow/hello_js_reverse_skill/releases/tag/v3.20.0) | ![1,480 stars](https://img.shields.io/badge/%E2%98%85-1%2C480-f3c969?labelColor=30363d) |
| **[js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill)**<br><sub>Skill</sub> | Expose browser encryption and decryption functions as callable APIs | <sub>2026-10-10</sub><br>[v2.2](https://github.com/Fausto-404/js-reverse-automation--skill/releases/tag/v2.2) | ![624 stars](https://img.shields.io/badge/%E2%98%85-624-f3c969?labelColor=30363d) |
| **[xbsReverseSkill](https://github.com/lwjjike/xbsReverseSkill)**<br><sub>Skill Suite</sub> | Combine AST analysis, protocol inspection, and browser environment emulation | <sub>2026-07-21</sub><br>[v1.0.0](https://github.com/lwjjike/xbsReverseSkill/releases/tag/v1.0.0) | ![400 stars](https://img.shields.io/badge/%E2%98%85-400-f3c969?labelColor=30363d) |

### Custom Browsers and Engine-Level Analysis

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse)**<br><sub>Custom Browser / Agent</sub> | Trace JS, JSVMP, and WASM execution inside the Firefox engine | <sub>2026-11-24</sub><br>[v0.27.2](https://github.com/WhiteNightShadow/firefox-reverse/releases/tag/v0.27.2) | ![1,103 stars](https://img.shields.io/badge/%E2%98%85-1%2C103-f3c969?labelColor=30363d) |

## IDA Pro Ecosystem

> MCP servers, data-export tools, in-app AI plugins, and multi-instance analysis interfaces for IDA Pro.

> [IDA Pro MCP upstream](https://github.com/mrexodia/ida-pro-mcp#installation-gui) recommends the official Hex-Rays server and plans to deprecate its legacy GUI MCP plugin; users staying with the project are directed to `idalib-mcp`. The official server requires IDA 9.4+, idalib, and Python 3.11+. Check compatibility with older IDA versions against the specific release and installation method. [ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs#install) versions track IDA versions: v9.5.x requires the released IDA 9.5 runtime, rather than an older version or the 9.5 beta.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp)**<br><sub>IDA Plugin / MCP</sub> | Use the official Hex-Rays MCP to coordinate GUI and headless IDA analysis | <sub>2026-12-22</sub><br>[v20261222.0.1](https://github.com/HexRaysSA/ida-mcp/releases/tag/v20261222.0.1) | ![1,858 stars](https://img.shields.io/badge/%E2%98%85-1%2C858-f3c969?labelColor=30363d) |
| **[IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)**<br><sub>MCP / idalib</sub> | Decompile, query cross-references, and organize symbols through `idalib-mcp` | <sub>2026-12-02</sub><br>[1.4.0](https://github.com/mrexodia/ida-pro-mcp/releases/tag/1.4.0) | ![13,859 stars](https://img.shields.io/badge/%E2%98%85-13%2C859-f3c969?labelColor=30363d) |
| **[IDASQL](https://github.com/allthingsida/idasql)**<br><sub>IDA Plugin / CLI / HTTP / MCP</sub> | Query functions, types, and cross-references, and edit a live IDA database with SQL | <sub>2026-12-22</sub><br>[v0.0.22](https://github.com/allthingsida/idasql/releases/tag/v0.0.22) | ![488 stars](https://img.shields.io/badge/%E2%98%85-488-f3c969?labelColor=30363d) |
| **[IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP)**<br><sub>IDA Plugin / Export Tool</sub> | Export IDA analysis in bulk for indexing by AI coding tools | <sub>2026-07-26</sub> | ![2,099 stars](https://img.shields.io/badge/%E2%98%85-2%2C099-f3c969?labelColor=30363d) |
| **[Gepetto](https://github.com/JusticeRage/Gepetto)**<br><sub>IDA AI Plugin</sub> | Use local or cloud models inside IDA to explain functions and suggest names | <sub>2026-08-15</sub><br>[v1.5.1](https://github.com/JusticeRage/Gepetto/releases/tag/v1.5.1) | ![3,503 stars](https://img.shields.io/badge/%E2%98%85-3%2C503-f3c969?labelColor=30363d) |
| **[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs)**<br><sub>MCP</sub> | Run headless IDA analysis on servers and in automated pipelines | <sub>2026-12-14</sub><br>[v9.5.4](https://github.com/blacktop/ida-mcp-rs/releases/tag/v9.5.4) | ![929 stars](https://img.shields.io/badge/%E2%98%85-929-f3c969?labelColor=30363d) |
| **[ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp)**<br><sub>IDA Plugin / MCP</sub> | Analyze multiple binaries in parallel and compare functions through one endpoint | <sub>2026-12-12</sub> | ![482 stars](https://img.shields.io/badge/%E2%98%85-482-f3c969?labelColor=30363d) |

> IDASQL requires IDA Pro 9.2–9.5 and a matching build; headless mode uses idalib, and pseudocode features require the Hex-Rays decompiler. Its SQL virtual tables operate directly on the current IDA database, with changes reflected immediately in IDA.

## Ghidra Ecosystem

> MCP servers, native extensions, in-app AI plugins, headless automation interfaces, and agents that use Ghidra as their analysis backend.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra MCP Server](https://github.com/bethington/ghidra-mcp)**<br><sub>Ghidra Plugin / MCP</sub> | Run batch analysis and inspect P-code or debugger data in GUI or headless mode | <sub>2026-12-23</sub><br>[v7.2.0](https://github.com/bethington/ghidra-mcp/releases/tag/v7.2.0) | ![6,566 stars](https://img.shields.io/badge/%E2%98%85-6%2C566-f3c969?labelColor=30363d) |
| **[auto-re-agent](https://github.com/Dryxio/reagent)**<br><sub>Agent / Ghidra Backend</sub> | Reconstruct C/C++ functions from decompilation and verify them with build tests | <sub>2026-09-09</sub><br>[v0.4.0](https://github.com/Dryxio/reagent/releases/tag/v0.4.0) | ![2,508 stars](https://img.shields.io/badge/%E2%98%85-2%2C508-f3c969?labelColor=30363d) |
| **[reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant)**<br><sub>Ghidra Plugin / MCP</sub> | Inspect Ghidra decompilation and organize data types and comments through MCP | <sub>2026-12-22</sub><br>[v7.3.2](https://github.com/cyberkaida/reverse-engineering-assistant/releases/tag/v7.3.2) | ![1,021 stars](https://img.shields.io/badge/%E2%98%85-1%2C021-f3c969?labelColor=30363d) |
| **[GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP)**<br><sub>Native Ghidra Extension / MCP</sub> | Run live analysis and agent tool calls through an in-process Ghidra server | <sub>2026-11-23</sub><br>[3.1.0](https://github.com/symgraph/GhidrAssistMCP/releases/tag/3.1.0) | ![830 stars](https://img.shields.io/badge/%E2%98%85-830-f3c969?labelColor=30363d) |
| **[GhidraGPT](https://github.com/weirdmachine64/GhidraGPT)**<br><sub>Ghidra AI Plugin</sub> | Chat with multiple model providers in Ghidra to explain functions and name symbols | <sub>2026-07-22</sub><br>[v1.4.0](https://github.com/weirdmachine64/GhidraGPT/releases/tag/v1.4.0) | ![861 stars](https://img.shields.io/badge/%E2%98%85-861-f3c969?labelColor=30363d) |
| **[PyGhidra-MCP](https://github.com/clearbluejar/pyghidra-mcp)**<br><sub>CLI / MCP</sub> | Script headless PyGhidra analysis or share the state of a GUI session | <sub>2026-12-24</sub><br>[v0.3.0](https://github.com/clearbluejar/pyghidra-mcp/releases/tag/v0.3.0) | ![477 stars](https://img.shields.io/badge/%E2%98%85-477-f3c969?labelColor=30363d) |
| **[OGhidra](https://github.com/llnl/OGhidra)**<br><sub>Ghidra Plugin / Agent</sub> | Query Ghidra analysis in natural language and build knowledge graphs | <sub>2026-12-08</sub> | ![477 stars](https://img.shields.io/badge/%E2%98%85-477-f3c969?labelColor=30363d) |

## Binary and Native Reverse Engineering

> radare2, Binary Ninja, dynamic debuggers, memory-analysis tools, and cross-tool reverse engineering agents.

### radare2 Ecosystem

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Radare2 MCP Server](https://github.com/radareorg/radare2-mcp)**<br><sub>radare2 Plugin / MCP</sub> | Connect local or remote radare2 sessions to agents for headless or read-only analysis | <sub>2026-12-09</sub><br>[1.9.0](https://github.com/radareorg/radare2-mcp/releases/tag/1.9.0) | ![399 stars](https://img.shields.io/badge/%E2%98%85-399-f3c969?labelColor=30363d) |
| **[r2ai](https://github.com/radareorg/r2ai)**<br><sub>radare2 AI Plugin</sub> | Explain, name, and decompile functions in radare2 with local or remote models | <sub>2026-12-21</sub><br>[1.5.4](https://github.com/radareorg/r2ai/releases/tag/1.5.4) | ![559 stars](https://img.shields.io/badge/%E2%98%85-559-f3c969?labelColor=30363d) |

### Python Reverse Engineering and Deobfuscation

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[de4py](https://github.com/Fadi002/de4py)**<br><sub>Python Deobfuscator / AI</sub> | Inspect obfuscated or packed Python code with behavior monitoring and Ollama | <sub>2026-12-03</sub><br>[v3.3.2-stable](https://github.com/Fadi002/de4py/releases/tag/v3.3.2-stable) | ![1,020 stars](https://img.shields.io/badge/%E2%98%85-1%2C020-f3c969?labelColor=30363d) |

### .NET and Binary Diffing

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[DecompilerServer](https://github.com/pardeike/DecompilerServer)**<br><sub>MCP / Skill</sub> | Compare structure and methods across .NET assemblies, including Unity code (requires .NET 10) | <sub>2026-11-22</sub><br>[v1.5.0](https://github.com/pardeike/DecompilerServer/releases/tag/v1.5.0) | ![139 stars](https://img.shields.io/badge/%E2%98%85-139-f3c969?labelColor=30363d) |
| **[ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp)**<br><sub>.NET Decompiler / MCP</sub> | Find types and decompile methods in managed `.dll` and `.exe` files with ILSpy | <sub>2026-08-10</sub><br>[v1.0.3](https://github.com/bivex/ILSpy-Mcp/releases/tag/v1.0.3) | ![83 stars](https://img.shields.io/badge/%E2%98%85-83-f3c969?labelColor=30363d) |

### Dynamic Debugging and Memory Analysis

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge)**<br><sub>Cheat Engine Bridge / MCP</sub> | Scan process memory, follow pointer chains, and recover structures in Cheat Engine | <sub>2026-08-14</sub> | ![1,934 stars](https://img.shields.io/badge/%E2%98%85-1%2C934-f3c969?labelColor=30363d) |
| **[x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp)**<br><sub>x64dbg Plugin / MCP</sub> | Control breakpoints and inspect registers and memory in x64dbg or x32dbg | <sub>2026-10-28</sub><br>[v1.0.12](https://github.com/SetsunaYukiOvO/x64dbg-mcp/releases/tag/v1.0.12) | ![565 stars](https://img.shields.io/badge/%E2%98%85-565-f3c969?labelColor=30363d) |

### Other Reverse Engineering Integrations

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Rikugan](https://github.com/buzzer-re/Rikugan)**<br><sub>Agent / Plugin</sub> | Carry out multi-turn analysis inside IDA or Binary Ninja | <sub>2026-12-23</sub><br>[v2.1.0](https://github.com/buzzer-re/Rikugan/releases/tag/v2.1.0) | ![718 stars](https://img.shields.io/badge/%E2%98%85-718-f3c969?labelColor=30363d) |

## General Agents, Platforms, and Knowledge Bases

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-skill](https://github.com/zhaoxuya520/reverse-skill)**<br><sub>Skill / Router</sub> | Route authorized security research tasks across tools and produce reports | <sub>2026-11-14</sub><br>[v1.0.1](https://github.com/zhaoxuya520/reverse-skill/releases/tag/v1.0.1) | ![46,744 stars](https://img.shields.io/badge/%E2%98%85-46%2C744-f3c969?labelColor=30363d) |
| **[HexGraph](https://github.com/branover/hexgraph)**<br><sub>Local Workstation / Agent / MCP</sub> | Collect decompilation results, verification evidence, and notes for binary and firmware research | <sub>2026-08-15</sub><br>[hexgraph-v0.9.0](https://github.com/branover/hexgraph/releases/tag/hexgraph-v0.9.0) | ![23 stars](https://img.shields.io/badge/%E2%98%85-23-f3c969?labelColor=30363d) |
| **[revula](https://github.com/president-xd/revula)**<br><sub>MCP Platform</sub> | Orchestrate static analysis, dynamic debugging, and batch jobs through one MCP backend | <sub>2026-08-16</sub> | ![93 stars](https://img.shields.io/badge/%E2%98%85-93-f3c969?labelColor=30363d) |
| **[REA](https://github.com/morluto/rea)**<br><sub>Agent / CLI / MCP / Skill</sub> | Investigate native, Electron, or .NET apps locally, record evidence, and compare releases | <sub>2026-12-24</sub><br>[rea-agents-7.2.0](https://github.com/morluto/rea/releases/tag/rea-agents-7.2.0) | ![509,317 stars](https://img.shields.io/badge/%E2%98%85-509%2C317-f3c969?labelColor=30363d) |
| **[Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP)**<br><sub>MCP Platform</sub> | Combine radare2, YARA, Volatility, and other tools for analysis and forensics reports | <sub>2026-12-24</sub><br>[v3.3.0](https://github.com/sjkim1127/Reversecore_MCP/releases/tag/v3.3.0) | ![234 stars](https://img.shields.io/badge/%E2%98%85-234-f3c969?labelColor=30363d) |

## Android and iOS Security Analysis

> APK decompilation, API extraction, dynamic instrumentation, device management, traffic analysis, and mobile security knowledge bases.

### Android Static Analysis and Decompilation

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill)**<br><sub>Skill</sub> | Find Retrofit and OkHttp endpoints and call chains in Android apps | <sub>2026-12-15</sub><br>[v1.9.1](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/releases/tag/v1.9.1) | ![8,972 stars](https://img.shields.io/badge/%E2%98%85-8%2C972-f3c969?labelColor=30363d) |
| **[jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp)**<br><sub>JVM / MCP</sub> | Read APK/DEX source, resources, and cross-references in headless JADX | <sub>2026-12-23</sub><br>[v0.9.0](https://github.com/1013503897/jadx-headless-mcp/releases/tag/v0.9.0) | ![210 stars](https://img.shields.io/badge/%E2%98%85-210-f3c969?labelColor=30363d) |
| **[JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp)**<br><sub>JADX Plugin / MCP</sub> | Review APK code with live analysis context from the JADX interface | <sub>2026-12-01</sub><br>[v6.5.0](https://github.com/zinja-coder/jadx-ai-mcp/releases/tag/v6.5.0) | ![3,119 stars](https://img.shields.io/badge/%E2%98%85-3%2C119-f3c969?labelColor=30363d) |
| **[apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server)**<br><sub>Apktool / MCP</sub> | Decode and rebuild APKs with MCP access to manifests, resources, and Smali | <sub>2026-07-02</sub><br>[V3.0.2](https://github.com/zinja-coder/apktool-mcp-server/releases/tag/V3.0.2) | ![724 stars](https://img.shields.io/badge/%E2%98%85-724-f3c969?labelColor=30363d) |
| **[SOMCP](https://github.com/bilieebiliee1-design/SOMCP)**<br><sub>Native SO / MCP</sub> | Inspect native SO files, ELF structures, and disassembly on Android devices | <sub>2026-12-09</sub><br>[v1.0.23](https://github.com/bilieebiliee1-design/SOMCP/releases/tag/v1.0.23) | ![231 stars](https://img.shields.io/badge/%E2%98%85-231-f3c969?labelColor=30363d) |

### Dynamic Instrumentation and Device Control

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[FIRERPA](https://github.com/firerpa/lamda)**<br><sub>Android Platform / MCP / Agent</sub> | Manage Android devices remotely with UI automation, traffic inspection, and Frida | <sub>2026-12-06</sub><br>[v10.15](https://github.com/firerpa/lamda/releases/tag/v10.15) | ![8,841 stars](https://img.shields.io/badge/%E2%98%85-8%2C841-f3c969?labelColor=30363d) |
| **[frida-analykit](https://github.com/ZSA233/frida-analykit)**<br><sub>Frida Toolkit / MCP</sub> | Hook and inspect Android apps at runtime with Frida version management | <sub>2026-05-16</sub><br>[v2.1.4](https://github.com/ZSA233/frida-analykit/releases/tag/v2.1.4) | ![159 stars](https://img.shields.io/badge/%E2%98%85-159-f3c969?labelColor=30363d) |
| **[iOS MCP](https://github.com/witchan/ios-mcp)**<br><sub>MCP</sub> | Manage apps, files, logs, and input on jailbroken iOS devices | <sub>2026-09-27</sub><br>[v1.2.8](https://github.com/witchan/ios-mcp/releases/tag/v1.2.8) | ![728 stars](https://img.shields.io/badge/%E2%98%85-728-f3c969?labelColor=30363d) |

## Browser Automation and Traffic Analysis

> Browser control, anti-detection environments, proxy capture, protocol analysis, and all-in-one reverse engineering workstations.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)**<br><sub>Agent / CLI</sub> | Generate Python, JS, or TS API clients from browser traffic or HAR files | <sub>2026-12-23</sub><br>[v0.19.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0) | ![9,082 stars](https://img.shields.io/badge/%E2%98%85-9%2C082-f3c969?labelColor=30363d) |
| **[Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp)**<br><sub>MCP</sub> | Automate a browser with isolated sessions and configurable fingerprints and proxies | <sub>2026-12-19</sub><br>[v2.8.1](https://github.com/whit3rabbit/camoufox-mcp/releases/tag/v2.8.1) | ![61 stars](https://img.shields.io/badge/%E2%98%85-61-f3c969?labelColor=30363d) |
| **[mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp)**<br><sub>mitmproxy / MCP</sub> | Search, inspect, and replay HTTP(S) traffic in mitmproxy through MCP | <sub>2026-11-06</sub><br>[v0.8.0](https://github.com/snapspecter/mitmproxy-mcp/releases/tag/v0.8.0) | ![149 stars](https://img.shields.io/badge/%E2%98%85-149-f3c969?labelColor=30363d) |
| **[CipherBridge](https://github.com/CuriousLearnerDev/CipherBridge)**<br><sub>Desktop Workstation / AI Agent</sub> | Bridge encrypted app or web traffic into Burp for analysis | <sub>2026-11-15</sub><br>[5.0](https://github.com/CuriousLearnerDev/CipherBridge/releases/tag/5.0) | ![482 stars](https://img.shields.io/badge/%E2%98%85-482-f3c969?labelColor=30363d) |
| **[Anything Analyzer](https://github.com/Mouseww/anything-analyzer)**<br><sub>Desktop Workstation</sub> | Analyze protocols with a browser, proxy, and hooks in one desktop workstation | <sub>2026-12-11</sub><br>[v3.7.2](https://github.com/Mouseww/anything-analyzer/releases/tag/v3.7.2) | ![4,001 stars](https://img.shields.io/badge/%E2%98%85-4%2C001-f3c969?labelColor=30363d) |

## Foundational Reverse Engineering Tools (Non-AI)

> These foundational tools cover decompilation, debugging, instrumentation, symbolic execution, and traffic analysis. They are not counted as formal AI projects; related AI interfaces appear in the corresponding ecosystem sections.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)**<br><sub>Decompiler / Analysis Framework</sub> | Decompile native binaries, recover types, and run headless scripts across platforms | <sub>2026-12-23</sub><br>[Ghidra_12.2_build](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build) | ![103,877 stars](https://img.shields.io/badge/%E2%98%85-103%2C877-f3c969?labelColor=30363d) |
| **[jadx](https://github.com/skylot/jadx)**<br><sub>Android Decompiler</sub> | Decompile APK/DEX to Java and inspect cross-references and resources | <sub>2026-12-22</sub><br>[v1.5.7](https://github.com/skylot/jadx/releases/tag/v1.5.7) | ![52,446 stars](https://img.shields.io/badge/%E2%98%85-52%2C446-f3c969?labelColor=30363d) |
| **[Apktool](https://github.com/iBotPeaches/Apktool)**<br><sub>APK Decoding / Rebuild Tool</sub> | Decode APK resources and Smali, then rebuild after inspection or edits | <sub>2026-12-23</sub><br>[v3.0.3](https://github.com/iBotPeaches/Apktool/releases/tag/v3.0.3) | ![27,689 stars](https://img.shields.io/badge/%E2%98%85-27%2C689-f3c969?labelColor=30363d) |
| **[Frida](https://github.com/frida/frida)**<br><sub>Dynamic Instrumentation Toolkit</sub> | Observe runtime behavior, trace functions, and run instrumentation scripts | <sub>2026-12-23</sub><br>[17.32.3](https://github.com/frida/frida/releases/tag/17.32.3) | ![23,326 stars](https://img.shields.io/badge/%E2%98%85-23%2C326-f3c969?labelColor=30363d) |
| **[ILSpy](https://github.com/icsharpcode/ILSpy)**<br><sub>.NET Decompiler</sub> | Browse .NET types and metadata and decompile methods to C# | <sub>2026-12-20</sub><br>[v11.3](https://github.com/icsharpcode/ILSpy/releases/tag/v11.3) | ![27,395 stars](https://img.shields.io/badge/%E2%98%85-27%2C395-f3c969?labelColor=30363d) |
| **[radare2](https://github.com/radareorg/radare2)**<br><sub>CLI / Analysis Framework</sub> | Disassemble, debug, and script binary analysis from the terminal | <sub>2026-12-23</sub><br>[6.2.6](https://github.com/radareorg/radare2/releases/tag/6.2.6) | ![25,710 stars](https://img.shields.io/badge/%E2%98%85-25%2C710-f3c969?labelColor=30363d) |
| **[x64dbg](https://github.com/x64dbg/x64dbg)**<br><sub>Windows Debugger</sub> | Debug Windows x64/x86 programs with breakpoints, register views, and memory inspection | <sub>2026-12-05</sub><br>[2026.05.27](https://github.com/x64dbg/x64dbg/releases/tag/2026.05.27) | ![50,681 stars](https://img.shields.io/badge/%E2%98%85-50%2C681-f3c969?labelColor=30363d) |
| **[angr](https://github.com/angr/angr)**<br><sub>Binary Analysis / Symbolic Execution Framework</sub> | Recover control flow and use symbolic execution to explore paths and solve constraints | <sub>2026-12-24</sub> | ![9,553 stars](https://img.shields.io/badge/%E2%98%85-9%2C553-f3c969?labelColor=30363d) |
| **[mitmproxy](https://github.com/mitmproxy/mitmproxy)**<br><sub>HTTP/HTTPS Proxy</sub> | Inspect or replay HTTP(S) requests interactively and extend the proxy with Python | <sub>2026-12-18</sub><br>[v12.3.2](https://github.com/mitmproxy/mitmproxy/releases/tag/v12.3.2) | ![48,004 stars](https://img.shields.io/badge/%E2%98%85-48%2C004-f3c969?labelColor=30363d) |
| **[Rizin](https://github.com/rizinorg/rizin)**<br><sub>CLI / Analysis Framework</sub> | Disassemble, debug, and integrate scripts in a CLI framework forked from radare2 | <sub>2026-12-23</sub><br>[v0.9.1](https://github.com/rizinorg/rizin/releases/tag/v0.9.1) | ![4,351 stars](https://img.shields.io/badge/%E2%98%85-4%2C351-f3c969?labelColor=30363d) |
| **[wxapkg](https://github.com/wux1an/wxapkg)**<br><sub>Desktop Tool</sub> | Scan, decrypt, and unpack WeChat Mini Program `.wxapkg` files | <sub>2026-04-28</sub><br>[v2.0.0](https://github.com/wux1an/wxapkg/releases/tag/v2.0.0) | ![4,508 stars](https://img.shields.io/badge/%E2%98%85-4%2C508-f3c969?labelColor=30363d) |
| **[zhong-wechat-wmpf-debugger](https://github.com/netz888/zhong-wechat-wmpf-debugger)**<br><sub>Debugging Tool</sub> | Use F12 debugging and DevTools with WeChat Mini Programs on Windows | <sub>2026-07-18</sub><br>[v1.3.0](https://github.com/netz888/zhong-wechat-wmpf-debugger/releases/tag/v1.3.0) | ![140 stars](https://img.shields.io/badge/%E2%98%85-140-f3c969?labelColor=30363d) |

## Watchlist

> These projects closely match the scope of this list, but their maintenance continuity, maturity, use boundaries, or overlap with existing entries still merits observation. Watchlist placement does not mean they should not be tested.

| Project | Best For | Updates | Stars |
| :--- | :--- | :--- | :---: |
| **[ReArk](https://github.com/lkimuk/ReArk)**<br><sub>Desktop Workstation / Agent</sub> | Inspect HarmonyOS, Android, and iOS packages and devices from one workbench | <sub>2026-12-08</sub><br>[v1.3.0](https://github.com/lkimuk/ReArk/releases/tag/v1.3.0) | ![1,084 stars](https://img.shields.io/badge/%E2%98%85-1%2C084-f3c969?labelColor=30363d) |
| **[DexDec](https://github.com/asLody/dexdec)**<br><sub>Decompiler / MCP / Desktop Workstation</sub> | Decompile APK/DEX to Java or Kotlin on demand and share GUI context with AI | <sub>2026-08-25</sub><br>[v1.0.2](https://github.com/asLody/dexdec/releases/tag/v1.0.2) | ![145 stars](https://img.shields.io/badge/%E2%98%85-145-f3c969?labelColor=30363d) |
| **[IDAssist](https://github.com/symgraph/IDAssist)**<br><sub>IDA AI Plugin / MCP Client</sub> | Use semantic search and agent tooling inside IDA | <sub>2026-12-04</sub><br>[2.4.0](https://github.com/symgraph/IDAssist/releases/tag/2.4.0) | ![925 stars](https://img.shields.io/badge/%E2%98%85-925-f3c969?labelColor=30363d) |
| **[Cerberus RE](https://github.com/OwenPawl/cerberus-re-skill)**<br><sub>Skill / CLI / MCP</sub> | Correlate static and runtime evidence for Apple binaries (runtime analysis requires macOS) | <sub>2026-08-30</sub> | ![225 stars](https://img.shields.io/badge/%E2%98%85-225-f3c969?labelColor=30363d) |
| **[leanrea](https://github.com/aicodeking/leanrea)**<br><sub>Skill</sub> | Triage Electron, native, or .NET programs with local CLI tools | <sub>2026-10-17</sub> | ![5,602 stars](https://img.shields.io/badge/%E2%98%85-5%2C602-f3c969?labelColor=30363d) |
| **[Seep-Reverse-Lab](https://github.com/angusdevgo/Seep-Reverse-Lab)**<br><sub>Workstation / MCP / Skill</sub> | Orchestrate Android and native analysis while recording findings and authorization scope | <sub>2026-12-22</sub><br>[v1.15.0](https://github.com/angusdevgo/Seep-Reverse-Lab/releases/tag/v1.15.0) | ![2,903 stars](https://img.shields.io/badge/%E2%98%85-2%2C903-f3c969?labelColor=30363d) |
| **[WinDbg MCP (third-party)](https://github.com/memoryforensics1/windbg-mcp)**<br><sub>WinDbg / MCP</sub> | Connect MCP clients to WinDbg kernel and user-mode debugging, including DbgEng and TTD | <sub>2026-10-07</sub> | ![50 stars](https://img.shields.io/badge/%E2%98%85-50-f3c969?labelColor=30363d) |
| **[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)**<br><sub>Ghidra Plugin / MCP</sub> | Expose Ghidra decompilation and function information to AI clients | <sub>2026-10-10</sub><br>[2.0](https://github.com/LaurieWired/GhidraMCP/releases/tag/2.0) | ![12,386 stars](https://img.shields.io/badge/%E2%98%85-12%2C386-f3c969?labelColor=30363d) |
| **[VortexDBG](https://github.com/carlosadrianosj/VortexDBG)**<br><sub>Android Emulator / MCP</sub> | Emulate Android native libraries and DEX/Java together off-device and inspect JNI calls | <sub>2026-07-16</sub> | ![14 stars](https://img.shields.io/badge/%E2%98%85-14-f3c969?labelColor=30363d) |
| **[droidsaw](https://github.com/droidsaw/droidsaw)**<br><sub>Android Decompiler / MCP</sub> | Inspect DEX, Hermes, and code paths across the React Native JS/Java bridge | <sub>2026-06-11</sub> | ![42 stars](https://img.shields.io/badge/%E2%98%85-42-f3c969?labelColor=30363d) |
| **[Charles MCP Server](https://github.com/heizaheiza/Charles-mcp)**<br><sub>MCP</sub> | Query live Charles Proxy traffic and recorded sessions from AI clients | <sub>2026-06-23</sub><br>[v3.0.3](https://github.com/heizaheiza/Charles-mcp/releases/tag/v3.0.3) | ![338 stars](https://img.shields.io/badge/%E2%98%85-338-f3c969?labelColor=30363d) |
| **[Diaphora MCP](https://github.com/xTeardx/diaphora-mcp)**<br><sub>IDA / Diaphora / MCP</sub> | Compare IDA databases, match functions, and inspect call-graph changes | <sub>2026-12-10</sub><br>[v3.0.1](https://github.com/xTeardx/diaphora-mcp/releases/tag/v3.0.1) | ![21 stars](https://img.shields.io/badge/%E2%98%85-21-f3c969?labelColor=30363d) |
| **[Reverify](https://github.com/2akouwu/reverify)**<br><sub>MCP / CLI / Verification Layer</sub> | Verify AI binary analysis claims against bytes, instructions, and behavior | <sub>2026-09-07</sub><br>[v0.11.0](https://github.com/2akouwu/reverify/releases/tag/v0.11.0) | ![1,372 stars](https://img.shields.io/badge/%E2%98%85-1%2C372-f3c969?labelColor=30363d) |
| **[usb-rea](https://github.com/emirmrkaljevic/usb-rea)**<br><sub>MCP / CLI</sub> | Infer protocols from USB captures and generate drivers for devices with Windows-only vendor software | <sub>2026-12-24</sub><br>[v0.7.27](https://github.com/emirmrkaljevic/usb-rea/releases/tag/v0.7.27) | ![1,506 stars](https://img.shields.io/badge/%E2%98%85-1%2C506-f3c969?labelColor=30363d) |
| **[Binfera](https://github.com/Karib0u/binfera)**<br><sub>Desktop Workstation / Web / CLI / MCP</sub> | Inspect PE, ELF, or Mach-O locally and review capa matches and version diffs | <sub>2026-12-17</sub><br>[v1.2.0](https://github.com/Karib0u/binfera/releases/tag/v1.2.0) | ![30 stars](https://img.shields.io/badge/%E2%98%85-30-f3c969?labelColor=30363d) |
| **[borer](https://github.com/borer-lol/borer)**<br><sub>Desktop Workstation / CLI / MCP</sub> | Decompile and emulate functions across architectures in Rust (MCP support is evolving) | <sub>2026-12-24</sub><br>[v0.3.6](https://github.com/borer-lol/borer/releases/tag/v0.3.6) | ![59 stars](https://img.shields.io/badge/%E2%98%85-59-f3c969?labelColor=30363d) |
| **[ReverseAI](https://github.com/dagoSte/reverseai)**<br><sub>CLI / MCP</sub> | Inspect binaries, APKs, or JS packages offline and trace findings to file bytes | <sub>2026-11-11</sub><br>[v0.9.0](https://github.com/dagoSte/reverseai/releases/tag/v0.9.0) | ![19 stars](https://img.shields.io/badge/%E2%98%85-19-f3c969?labelColor=30363d) |
| **[Marrow](https://github.com/utabk/marrow)**<br><sub>Desktop Workstation / MCP Client</sub> | Browse REA pseudocode and call graphs in a shared AI session (docs use a separate REA 6.8 install) | <sub>2026-11-04</sub><br>[v0.1.2](https://github.com/utabk/marrow/releases/tag/v0.1.2) | ![17 stars](https://img.shields.io/badge/%E2%98%85-17-f3c969?labelColor=30363d) |
| **[Traceglass](https://github.com/arhanali003/traceglass)**<br><sub>Skill</sub> | Trace feature entry points and outputs, compare builds, and report source locations (beta) | <sub>2026-11-06</sub><br>[v0.2.0b1](https://github.com/arhanali003/traceglass/releases/tag/v0.2.0b1) | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |

## Resources and Verification Examples

| Resource | Purpose |
| --- | --- |
| [awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | AI reversing project discovery; ratings use README and installation checks, not source-security or task validation |
| [awesome-reverse-engineering](https://github.com/morluto/awesome-reverse-engineering) | General reversing tools and learning resources curated by the REA authors |
| [Awesome REA (AIshihzong)](https://github.com/AIshihzong/awesome-reverse-engineer-anything) | AI reverse-engineering and rebuild cases, each tagged by whether its sources show REA was actually used, with an index by the replaced application and a summary of controlled REA comparisons; tags follow cited sources, not reproductions |
| [REA workflows](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/references/evidence-workflows.md) | REA companion references for evidence organization, version comparison, and reconstruction |
| [DX-Ball reconstruction case](https://github.com/N0zoM1z0/dx-ball) | Pinned compiler and differential checks against the original; still relies on original assets and some CRT objects, with behavior left to validate |
| [Reversed with AI](https://reversedwithai.com/) | Catalog of AI-assisted reverse engineering projects; links to original sources and records targets, models, and tools where reported. Outcomes are reported by project authors, not independently reproduced by this list. |

## Evaluation Criteria

| Criterion | What to Check |
| --- | --- |
| Tool type | Whether it is an MCP server, skill, plugin, agent, desktop application, or knowledge base; skills provide methods, while the other types connect to or operate tools |
| Analysis capabilities | Static analysis, dynamic analysis, traffic analysis, device control, browser automation, code reconstruction, and report generation |
| Write operations | Whether it supports renaming, comments, breakpoints, hooking, device actions, or browser state changes; back up analysis databases and test environments before use |
| Context usage | Support for on-demand loading, search, summaries, chunked reading, and minimal responses |
| Deliverables | Whether it preserves request and response samples, hook scripts, call chains, key code, environment dependencies, reproduction code, failure records, evidence, and reports |
| Deployment | Local desktop, headless service, Docker, virtual machine, jailbroken or rooted device, browser extension, or IDE plugin |
| Maintenance | Recent commits, issue responses, releases, installation documentation, supported client and software versions, and experimental features |
| Version boundaries | Capability differences among stable releases, prereleases, and default branches; compatibility and distinct capabilities of vendor and third-party interfaces |
| Validation evidence | CI coverage, real samples and devices, skipped or failed checks, independent reproduction, attempt counts, and model budgets; distinguish tool execution from task completion |
| Dependencies and costs | Upstream licenses, commercial software versions, hardware and device requirements, deployment and update costs, and data exposed through model calls or telemetry |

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
