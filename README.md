<div align="center">

# Awesome AI Reverse Engineering

AI 辅助逆向工程工具、MCP、Skill 与 Agent 清单

简体中文 | [English](README_EN.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

</div>

## 项目简介

Awesome AI Reverse Engineering 收集 AI 辅助逆向工具，覆盖 JavaScript 与 Web、二进制与原生程序、Android/iOS、浏览器自动化、网络流量和设备协议分析。

收录内容包括 MCP 服务器、Skill、IDA Pro/Ghidra/Binary Ninja/JADX 插件、Agent 和桌面工作站。

> **使用范围：** 仅用于自有系统、明确授权的安全测试、数字取证、教育培训和防御性安全研究。

## 工具形态说明

| 形态              | 作用                                          |
| --------------- | ------------------------------------------- |
| MCP Server     | 把浏览器、反编译器、调试器或设备能力提供给 AI 调用                 |
| Skill          | 为 AI 提供分析方法、任务步骤、判断标准和输出规范                  |
| IDE / RE 插件    | 把 AI 能力集成到 IDA、Ghidra、JADX、Binary Ninja 等工具 |
| Agent          | 根据目标规划任务、调用工具、验证结果并生成报告                     |
| 桌面工作站          | 将抓包、浏览器、Hook、AI 分析和结果管理集成在一个应用中             |
| 知识库            | 为 AI 提供漏洞模式、案例和测试思路，但不直接执行分析操作              |

> MCP 连接 AI 与分析工具，Skill 定义分析方法，Agent 负责规划、执行和验证。

## 目录

- [快速选型](#快速选型)
- [原厂接口参考](#原厂接口参考)
- [JavaScript 与 Web 逆向](#javascript-与-web-逆向)
- [IDA Pro 生态](#ida-pro-生态)
- [Ghidra 生态](#ghidra-生态)
- [二进制与原生程序逆向](#二进制与原生程序逆向)
- [通用 Agent、平台与知识库](#通用-agent平台与知识库)
- [Android 与 iOS 安全分析](#android-与-ios-安全分析)
- [浏览器自动化、流量与协议分析](#浏览器自动化流量与协议分析)
- [基础逆向工具（非 AI）](#基础逆向工具非-ai)
- [观察中项目](#观察中项目)
- [相关资源与验证案例](#相关资源与验证案例)
- [工具评估维度](#工具评估维度)
- [使用规范](#使用规范)
- [贡献指南](#贡献指南)

## 快速选型

### Web 与浏览器

| 需求 | 推荐项目 |
| --- | --- |
| 普通网页签名、参数和 Cookie 定位 | [JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp) |
| 综合型 JS、WASM、AST 和网络分析 | [jshookmcp](https://github.com/vmoranv/jshookmcp) |
| 将浏览器加密函数封装成接口 | [js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill) |
| 将网站流量转换为可复用 API 客户端 | [reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) |
| 证据采样与本地复现准备 | [JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp)（源码/网络导出） |
| 从 HAR 与脚本核对多步请求的依赖关系 | [spider-king-skill](https://github.com/aoyunyang/spider-king-skill) |
| 隔离浏览器会话和代理配置 | [Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp) |
| 在 Firefox 系浏览器中检查 JS 断点与调用栈 | [camoufox-reverse-mcp](https://github.com/WhiteNightShadow/camoufox-reverse-mcp) |
| 引擎级 JS、JSVMP、WASM 追踪 | [Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse) |

### IDA 与 Ghidra

| 需求 | 推荐项目 |
| --- | --- |
| IDA 9.4+ 的 GUI 与无头 AI 分析 | [Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp) |
| 通过 SQL 实时读写 IDA 数据库 | [IDASQL](https://github.com/allthingsida/idasql)（CLI / HTTP / MCP；IDA 9.2–9.5） |
| 通过 idalib 使用第三方 IDA MCP | [IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)（使用 `idalib-mcp`；新环境优先官方实现） |
| IDA 文件导出后交给 AI 分析 | [IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP) |
| 无头 IDA 服务 | [ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs)（v9.5.x 对应 IDA 9.5；旧版 IDA 需匹配版本） |
| 多个 IDA 实例并行分析 | [ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp) |
| IDA 内直接使用多种 AI 模型 | [Gepetto](https://github.com/JusticeRage/Gepetto)（需 IDA/Hex-Rays；支持本地模型） |
| Ghidra GUI 与无头 AI 分析 | [Ghidra MCP Server](https://github.com/bethington/ghidra-mcp) |
| 在 Ghidra 内直接使用本地或云端模型 | [GhidrAssist](https://github.com/symgraph/GhidrAssist) |
| 通过 CLI 获取 Ghidra 的结构化分析结果 | [ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc) |

### 二进制与原生程序

| 需求 | 推荐项目 |
| --- | --- |
| radare2 接入 AI Agent | [Radare2 MCP Server](https://github.com/radareorg/radare2-mcp) |
| Binary Ninja 6.0 AI 集成 | [Binary Ninja 内置 MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) |
| 从命令行查询 Binary Ninja 已打开的数据库 | [bn](https://github.com/banteg/bn)（需 GUI，个人许可证可用） |
| WinDbg 转储、用户态与内核调试 | [WinDbg 官方 MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) |
| x64dbg / x32dbg 动态调试 | [x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server)（原生插件）或 [x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp) |
| Cheat Engine 内存分析 | [Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) |
| .NET 反编译、多程序集与版本比较 | [DecompilerServer](https://github.com/pardeike/DecompilerServer)（需 .NET 10） |
| Python 代码反混淆与 AI 辅助分析 | [de4py](https://github.com/Fadi002/de4py) |
| 本地 Agent 逆向与证据管理 | [REA](https://github.com/morluto/rea) |
| 综合恶意软件、取证与二进制分析 | [Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP) |

### 移动端

| 需求 | 推荐项目 |
| --- | --- |
| Android API 提取和调用链分析 | [Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) |
| 无 GUI 的 APK/DEX 静态分析 | [jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp) |
| JADX 内交互式 AI 分析 | [JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp) |
| Apktool 解包、Smali 分析与重建 | [官方 Apktool CLI](https://github.com/iBotPeaches/Apktool) + 编码 Agent（非 MCP） |
| Android 原生 SO（.so）逆向 | [SOMCP](https://github.com/bilieebiliee1-design/SOMCP) |
| Android 多设备全栈动态分析 | [FIRERPA](https://github.com/firerpa/lamda) |

### 流量与协议

| 需求 | 推荐项目 |
| --- | --- |
| 在已有抓包工具中接入 AI | [Burp Suite](https://github.com/PortSwigger/mcp-server)、[HTTP Toolkit](https://github.com/httptoolkit/httptoolkit-server)、[Reqable](https://github.com/reqable/reqable-mcp-server) |
| mitmproxy 流量检查、修改与重放 | [mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp) |
| 离线分析 PCAP / PCAPNG 抓包 | [Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP)（需 tshark） |
| 从 USB 抓包推断设备协议 | [usb-rea](https://github.com/emirmrkaljevic/usb-rea)（Alpha） |
| 一体化协议分析工作站 | [Anything Analyzer](https://github.com/Mouseww/anything-analyzer) |

## 原厂接口参考

| 接口 | 能力与版本要求 | 选型限制 |
| --- | --- | --- |
| [Binary Ninja 内置 MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) | 6.0 起提供 GUI MCP，包含 Free 版；无头 MCP 使用 stdio | 无头版本随 macOS/Linux Commercial、Ultimate 提供；原生 Windows 安装包尚不包含无头二进制，可使用 GUI 接口或 Linux/WSL |
| [WinDbg 官方 MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) | WinDbg 1.2610.1001.0+；连接活动调试会话，支持转储、实时目标和 TTD | 正式支持 VS Code Copilot、Copilot CLI；其他客户端的兼容性和 MCP sampling 保护需另行核对。[Diagnostician](https://github.com/microsoft/win-dev-skills/tree/main/plugins/windbg)提供调查流程；与观察区第三方 WinDbg MCP 为不同实现 |
| [JEB 内置 MCP Server](https://pnfsoftware.com/jeb/manual/mcp/) | GUI；5.41 起支持 `-c --mcp` 无头模式；5.47 增加 APK 分析，5.48 增加 DEX 字节码写入和异步脚本 | 需相应 JEB 许可证；比较第三方插件时应核对独有能力。[版本记录](https://pnfsoftware.com/jeb/changelog) |
| [PortSwigger Burp MCP 扩展](https://github.com/PortSwigger/mcp-server) | 将 Burp Suite 会话接入 MCP 客户端，支持 Streamable HTTP 和 SSE；Burp Suite Professional 2026.12.1+ 已提供[内置 Burp MCP](https://portswigger.net/burp/documentation/desktop/tools/burp-mcp) | 扩展需单独安装；内置 Burp MCP 仅限 Professional 版并需登录 PortSwigger 账号开启 AI 功能，仅监听本机 |
| [HTTP Toolkit MCP](https://github.com/httptoolkit/httptoolkit-server) | 通过 `httptoolkit-server mcp` 向 AI 客户端提供流量分析工具（[官方 MCP 指南](https://httptoolkit.com/docs/guides/mcp/)） | 需配合桌面应用使用；免费版限制每会话读取次数并截断响应体，激活拦截器与修改规则需 Pro 版。详见 [MCP 命令实现](https://github.com/httptoolkit/httptoolkit-server/blob/main/src/commands/mcp.ts) |
| [Reqable MCP Server](https://github.com/reqable/reqable-mcp-server) | 需 Reqable v3.2.0+，通过 stdio 接入以测试请求、查询实时流量与历史会话 | 免费版仅支持 MCP 读操作，写操作需高级会员；GitHub 未识别标准许可证，复用源码前请核实授权 |

## JavaScript 与 Web 逆向

> JavaScript 运行时调试、请求链定位、Hook、混淆还原、WASM、协议分析和本地算法复现。

### 综合型 MCP

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[jshookmcp](https://github.com/vmoranv/jshookmcp)**<br><sub>MCP</sub> | 综合分析网页 JS、WASM 和网络流量，支持 CDP 与 AST 变换 | <sub>2026-12-27</sub><br>[release-0.4.6](https://github.com/vmoranv/jshookmcp/releases/tag/release-0.4.6) | ![2,194 stars](https://img.shields.io/badge/%E2%98%85-2%2C194-f3c969?labelColor=30363d) |
| **[JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp)**<br><sub>MCP</sub> | 在真实浏览器里定位请求参数、Cookie 和调用链 | <sub>2026-12-16</sub><br>[v5.0.0](https://github.com/zhizhuodemao/js-reverse-mcp/releases/tag/v5.0.0) | ![3,174 stars](https://img.shields.io/badge/%E2%98%85-3%2C174-f3c969?labelColor=30363d) |
| **[camoufox-reverse-mcp](https://github.com/WhiteNightShadow/camoufox-reverse-mcp)**<br><sub>Firefox / Camoufox MCP</sub> | 在 Firefox 系浏览器中设置 JS 断点，检查调用栈、作用域和运行时数据 | <sub>2026-12-18</sub><br>[v1.14.1](https://github.com/WhiteNightShadow/camoufox-reverse-mcp/releases/tag/v1.14.1) | ![624 stars](https://img.shields.io/badge/%E2%98%85-624-f3c969?labelColor=30363d) |

> camoufox-reverse-mcp 的 Gecko 引擎追踪需要定制浏览器。上游提醒，启用追踪会临时关闭 Firefox 内容沙箱。请在隔离的测试环境中使用。

### JS 逆向 Skill

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Stormbreaker](https://github.com/x64vbhv/stormbreaker)**<br><sub>Skill</sub> | Anti-obfuscation agent skill that recovers real logic by execution, coverage and differential proof instead of trusting decoy code. Authorized artifacts only. Works with Claude Code, Codex, Cursor, OpenCode, and other agents that read the SKILL.md format. Install: `npx skills add x64vbhv/stormbreaker`. MIT. | <sub>2026-12-28</sub> | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |
| **[hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill)**<br><sub>Skill</sub> | 串联网络捕获、源码定位和 JS 算法还原 | <sub>2026-12-18</sub><br>[v3.20.0](https://github.com/WhiteNightShadow/hello_js_reverse_skill/releases/tag/v3.20.0) | ![1,481 stars](https://img.shields.io/badge/%E2%98%85-1%2C481-f3c969?labelColor=30363d) |
| **[js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill)**<br><sub>Skill</sub> | 把浏览器里的加解密函数封装成可调用接口 | <sub>2026-10-10</sub><br>[v2.2](https://github.com/Fausto-404/js-reverse-automation--skill/releases/tag/v2.2) | ![627 stars](https://img.shields.io/badge/%E2%98%85-627-f3c969?labelColor=30363d) |
| **[spider-king-skill](https://github.com/aoyunyang/spider-king-skill)**<br><sub>Web 协议 Skill</sub> | 根据 HAR 和脚本梳理请求间的依赖关系，用已记录的样本核对本地复现结果 | <sub>2026-12-08</sub><br>[v8.0.0](https://github.com/aoyunyang/spider-king-skill/releases/tag/v8.0.0) | ![540 stars](https://img.shields.io/badge/%E2%98%85-540-f3c969?labelColor=30363d) |

### 定制浏览器与引擎级分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse)**<br><sub>定制浏览器 / Agent</sub> | 在 Firefox 引擎层追踪 JS、JSVMP 和 WASM 执行 | <sub>2026-12-27</sub><br>[v0.28.0](https://github.com/WhiteNightShadow/firefox-reverse/releases/tag/v0.28.0) | ![1,114 stars](https://img.shields.io/badge/%E2%98%85-1%2C114-f3c969?labelColor=30363d) |

## IDA Pro 生态

> IDA Pro 的 MCP 服务、数据导出工具、内置 AI 插件以及多实例分析接口。

> [IDA Pro MCP 上游](https://github.com/mrexodia/ida-pro-mcp#installation-gui)已推荐 Hex-Rays 官方实现，并计划弃用旧 GUI MCP 插件；继续使用该项目时，上游建议改用 `idalib-mcp`。官方实现要求 IDA 9.4+、idalib 和 Python 3.11+；旧版 IDA 的兼容性应按具体发布版与安装方式核对。[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs#install) 的版本与 IDA 对应，v9.5.x 需要正式版 IDA 9.5，不能直接套用到旧版或 9.5 beta。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp)**<br><sub>IDA 插件 / MCP</sub> | 用 Hex-Rays 官方 MCP 协调 GUI 与无头 IDA，共享分析数据库 | <sub>2026-12-22</sub><br>[v20261222.0.1](https://github.com/HexRaysSA/ida-mcp/releases/tag/v20261222.0.1) | ![1,873 stars](https://img.shields.io/badge/%E2%98%85-1%2C873-f3c969?labelColor=30363d) |
| **[IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)**<br><sub>MCP / idalib</sub> | 用 `idalib-mcp` 做反编译、交叉引用查询和符号整理 | <sub>2026-12-02</sub><br>[1.4.0](https://github.com/mrexodia/ida-pro-mcp/releases/tag/1.4.0) | ![13,885 stars](https://img.shields.io/badge/%E2%98%85-13%2C885-f3c969?labelColor=30363d) |
| **[IDASQL](https://github.com/allthingsida/idasql)**<br><sub>IDA 插件 / CLI / HTTP / MCP</sub> | 通过 SQL 查询函数、类型和交叉引用，并修改当前 IDA 数据库。参见[配套 Skill](https://github.com/allthingsida/idasql-skills) | <sub>2026-12-22</sub><br>[v0.0.22](https://github.com/allthingsida/idasql/releases/tag/v0.0.22) | ![489 stars](https://img.shields.io/badge/%E2%98%85-489-f3c969?labelColor=30363d) |
| **[IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP)**<br><sub>IDA 插件 / 导出工具</sub> | 批量导出 IDA 分析结果，交给 AI 编码工具建立索引（GitHub 未识别标准许可证） | <sub>2026-07-26</sub> | ![2,102 stars](https://img.shields.io/badge/%E2%98%85-2%2C102-f3c969?labelColor=30363d) |
| **[Gepetto](https://github.com/JusticeRage/Gepetto)**<br><sub>IDA AI 插件</sub> | 在 IDA 中调用本地或云端模型解释函数、建议命名 | <sub>2026-08-15</sub><br>[v1.5.1](https://github.com/JusticeRage/Gepetto/releases/tag/v1.5.1) | ![3,503 stars](https://img.shields.io/badge/%E2%98%85-3%2C503-f3c969?labelColor=30363d) |
| **[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs)**<br><sub>MCP</sub> | 在服务器或流水线中运行无头 IDA 分析 | <sub>2026-12-14</sub><br>[v9.5.4](https://github.com/blacktop/ida-mcp-rs/releases/tag/v9.5.4) | ![935 stars](https://img.shields.io/badge/%E2%98%85-935-f3c969?labelColor=30363d) |
| **[ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp)**<br><sub>IDA 插件 / MCP</sub> | 通过一个端点并行分析多份二进制，比较跨样本函数 | <sub>2026-12-12</sub> | ![482 stars](https://img.shields.io/badge/%E2%98%85-482-f3c969?labelColor=30363d) |

> IDASQL 需 IDA Pro 9.2–9.5 及对应版本的构建；无头模式使用 idalib，伪代码功能需 Hex-Rays 反编译器。SQL 虚拟表直接操作当前 IDA 数据库，修改会立即反映在 IDA 中。

## Ghidra 生态

> GhidrAssist 在 Ghidra 内调用模型，GhidrAssistMCP 向外部客户端提供分析工具。两者可配合使用。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra MCP Server](https://github.com/bethington/ghidra-mcp)**<br><sub>Ghidra 插件 / MCP</sub> | 在 Ghidra GUI 或无头模式中批量分析，查看 P-code 和调试数据 | <sub>2026-12-27</sub><br>[v7.3.0](https://github.com/bethington/ghidra-mcp/releases/tag/v7.3.0) | ![6,587 stars](https://img.shields.io/badge/%E2%98%85-6%2C587-f3c969?labelColor=30363d) |
| **[auto-re-agent](https://github.com/Dryxio/reagent)**<br><sub>Agent / Ghidra 后端</sub> | 从反编译结果重建 C/C++ 函数，并用构建测试核对行为 | <sub>2026-09-09</sub><br>[v0.4.0](https://github.com/Dryxio/reagent/releases/tag/v0.4.0) | ![2,513 stars](https://img.shields.io/badge/%E2%98%85-2%2C513-f3c969?labelColor=30363d) |
| **[reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant)**<br><sub>Ghidra 插件 / MCP</sub> | 通过 MCP 查看 Ghidra 反编译结果、整理类型和注释 | <sub>2026-12-22</sub><br>[v7.3.2](https://github.com/cyberkaida/reverse-engineering-assistant/releases/tag/v7.3.2) | ![1,031 stars](https://img.shields.io/badge/%E2%98%85-1%2C031-f3c969?labelColor=30363d) |
| **[GhidrAssist](https://github.com/symgraph/GhidrAssist)**<br><sub>Ghidra AI 插件</sub> | 在 Ghidra 11.0+ 内用本地或云端模型解释函数、查询程序语义图 | <sub>2026-12-12</sub><br>[2.3.0](https://github.com/symgraph/GhidrAssist/releases/tag/2.3.0) | ![796 stars](https://img.shields.io/badge/%E2%98%85-796-f3c969?labelColor=30363d) |
| **[GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP)**<br><sub>Ghidra 原生扩展 / MCP</sub> | 在 Ghidra 进程内提供实时分析和 Agent 工具调用 | <sub>2026-12-26</sub><br>[3.4.0](https://github.com/symgraph/GhidrAssistMCP/releases/tag/3.4.0) | ![833 stars](https://img.shields.io/badge/%E2%98%85-833-f3c969?labelColor=30363d) |
| **[ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc)**<br><sub>Ghidra / CLI / Skill</sub> | 复用常驻 Ghidra 会话，通过 CLI 向编码助手返回结构化分析结果 | <sub>2026-12-24</sub><br>[v0.3.0](https://github.com/cellebrite-labs/ghidra-rpc/releases/tag/v0.3.0) | ![410 stars](https://img.shields.io/badge/%E2%98%85-410-f3c969?labelColor=30363d) |
| **[PyGhidra-MCP](https://github.com/clearbluejar/pyghidra-mcp)**<br><sub>CLI / MCP</sub> | 用 PyGhidra 编写无头分析脚本，也可共享 GUI 分析状态 | <sub>2026-12-24</sub><br>[v0.3.0](https://github.com/clearbluejar/pyghidra-mcp/releases/tag/v0.3.0) | ![480 stars](https://img.shields.io/badge/%E2%98%85-480-f3c969?labelColor=30363d) |
| **[OGhidra](https://github.com/llnl/OGhidra)**<br><sub>Ghidra 插件 / Agent</sub> | 在 Ghidra 内用自然语言查询分析结果并构建知识图谱 | <sub>2026-12-08</sub> | ![477 stars](https://img.shields.io/badge/%E2%98%85-477-f3c969?labelColor=30363d) |

> ghidra-rpc 的 README 声明使用 MIT 许可，仓库根目录未见独立的许可证文件。

## 二进制与原生程序逆向

> radare2、Binary Ninja、动态调试器、内存分析工具以及跨工具逆向 Agent。

### radare2 生态

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Radare2 MCP Server](https://github.com/radareorg/radare2-mcp)**<br><sub>radare2 插件 / MCP</sub> | 把本地或远程 radare2 会话接入 Agent，支持无头和只读分析 | <sub>2026-12-09</sub><br>[1.9.0](https://github.com/radareorg/radare2-mcp/releases/tag/1.9.0) | ![402 stars](https://img.shields.io/badge/%E2%98%85-402-f3c969?labelColor=30363d) |
| **[r2ai](https://github.com/radareorg/r2ai)**<br><sub>radare2 AI 插件</sub> | 在 radare2 中用本地或云端模型解释、命名和辅助反编译 | <sub>2026-12-27</sub><br>[1.5.4](https://github.com/radareorg/r2ai/releases/tag/1.5.4) | ![560 stars](https://img.shields.io/badge/%E2%98%85-560-f3c969?labelColor=30363d) |

### Binary Ninja 生态

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[bn](https://github.com/banteg/bn)**<br><sub>Binary Ninja 插件 / CLI / Skill</sub> | 从命令行查询 GUI 已打开的数据库，预览并核对修改（可用个人许可证） | <sub>2026-11-17</sub><br>[v0.16.0](https://github.com/banteg/bn/releases/tag/v0.16.0) | ![225 stars](https://img.shields.io/badge/%E2%98%85-225-f3c969?labelColor=30363d) |

### Python 逆向与反混淆

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[de4py](https://github.com/Fadi002/de4py)**<br><sub>Python 反混淆工具 / AI</sub> | 分析混淆或打包后的 Python 程序，结合行为监控和 Ollama | <sub>2026-12-03</sub><br>[v3.3.2-stable](https://github.com/Fadi002/de4py/releases/tag/v3.3.2-stable) | ![1,021 stars](https://img.shields.io/badge/%E2%98%85-1%2C021-f3c969?labelColor=30363d) |

### .NET 与二进制对比

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[DecompilerServer](https://github.com/pardeike/DecompilerServer)**<br><sub>MCP / Skill</sub> | 比较多个 .NET 程序集的结构与方法，覆盖 Unity 托管代码（需 .NET 10） | <sub>2026-11-22</sub><br>[v1.5.0](https://github.com/pardeike/DecompilerServer/releases/tag/v1.5.0) | ![139 stars](https://img.shields.io/badge/%E2%98%85-139-f3c969?labelColor=30363d) |

### 动态调试与内存分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge)**<br><sub>Cheat Engine 桥接 / MCP</sub> | 通过 Cheat Engine 扫描进程内存、跟踪指针链并恢复结构 | <sub>2026-08-14</sub> | ![1,941 stars](https://img.shields.io/badge/%E2%98%85-1%2C941-f3c969?labelColor=30363d) |
| **[x64dbg-mcp-server](https://github.com/duty1g/x64dbg-mcp-server)**<br><sub>x64dbg 原生插件 / MCP</sub> | 通过 Zig 原生插件接入 x64dbg 或 x32dbg，无需 Python 或 .NET 运行时 | <sub>2026-11-25</sub><br>[v1.9](https://github.com/duty1g/x64dbg-mcp-server/releases/tag/v1.9) | ![3,050 stars](https://img.shields.io/badge/%E2%98%85-3%2C050-f3c969?labelColor=30363d) |
| **[x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp)**<br><sub>x64dbg 插件 / MCP</sub> | 在 x64dbg 或 x32dbg 中设置断点、查看寄存器和内存 | <sub>2026-10-28</sub><br>[v1.0.12](https://github.com/SetsunaYukiOvO/x64dbg-mcp/releases/tag/v1.0.12) | ![566 stars](https://img.shields.io/badge/%E2%98%85-566-f3c969?labelColor=30363d) |

### 其他逆向软件集成

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Rikugan](https://github.com/buzzer-re/Rikugan)**<br><sub>Agent / 插件</sub> | 在 IDA 或 Binary Ninja 界面里连续对话分析 | <sub>2026-12-23</sub><br>[v2.1.0](https://github.com/buzzer-re/Rikugan/releases/tag/v2.1.0) | ![720 stars](https://img.shields.io/badge/%E2%98%85-720-f3c969?labelColor=30363d) |

## 通用 Agent、平台与知识库

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-skill](https://github.com/zhaoxuya520/reverse-skill)**<br><sub>Skill / Router</sub> | 为授权安全研究挑选工具、串联分析步骤并生成报告 | <sub>2026-11-14</sub><br>[v1.0.1](https://github.com/zhaoxuya520/reverse-skill/releases/tag/v1.0.1) | ![46,954 stars](https://img.shields.io/badge/%E2%98%85-46%2C954-f3c969?labelColor=30363d) |
| **[REA](https://github.com/morluto/rea)**<br><sub>Agent / CLI / MCP / Skill</sub> | 在本地调查原生、Electron 或 .NET 应用，保存证据并比较版本 | <sub>2026-12-28</sub><br>[rea-agents-7.2.0](https://github.com/morluto/rea/releases/tag/rea-agents-7.2.0) | ![513,263 stars](https://img.shields.io/badge/%E2%98%85-513%2C263-f3c969?labelColor=30363d) |
| **[Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP)**<br><sub>MCP 平台</sub> | 串联 radare2、YARA、Volatility 等工具，汇总分析和取证结果 | <sub>2026-12-24</sub><br>[v3.3.0](https://github.com/sjkim1127/Reversecore_MCP/releases/tag/v3.3.0) | ![234 stars](https://img.shields.io/badge/%E2%98%85-234-f3c969?labelColor=30363d) |

## Android 与 iOS 安全分析

> APK 反编译、API 提取、动态插桩、设备管理、流量分析和移动安全知识库。

### Android 静态分析与反编译

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill)**<br><sub>Skill</sub> | 从 Android 应用定位 Retrofit、OkHttp 接口和调用链 | <sub>2026-12-15</sub><br>[v1.9.1](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/releases/tag/v1.9.1) | ![8,996 stars](https://img.shields.io/badge/%E2%98%85-8%2C996-f3c969?labelColor=30363d) |
| **[jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp)**<br><sub>JVM / MCP</sub> | 无 GUI 地读取 APK/DEX 源码、资源和交叉引用 | <sub>2026-12-23</sub><br>[v0.9.0](https://github.com/1013503897/jadx-headless-mcp/releases/tag/v0.9.0) | ![218 stars](https://img.shields.io/badge/%E2%98%85-218-f3c969?labelColor=30363d) |
| **[JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp)**<br><sub>JADX 插件 / MCP</sub> | 在 JADX 界面中结合上下文阅读和审查 APK 代码 | <sub>2026-12-01</sub><br>[v6.5.0](https://github.com/zinja-coder/jadx-ai-mcp/releases/tag/v6.5.0) | ![3,124 stars](https://img.shields.io/badge/%E2%98%85-3%2C124-f3c969?labelColor=30363d) |
| **[SOMCP](https://github.com/bilieebiliee1-design/SOMCP)**<br><sub>原生 SO / MCP</sub> | 在 Android 设备上分析原生 SO，查看 ELF 结构和反汇编 | <sub>2026-12-09</sub><br>[v1.0.23](https://github.com/bilieebiliee1-design/SOMCP/releases/tag/v1.0.23) | ![230 stars](https://img.shields.io/badge/%E2%98%85-230-f3c969?labelColor=30363d) |

### 动态插桩与设备控制

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[FIRERPA](https://github.com/firerpa/lamda)**<br><sub>Android 平台 / MCP / Agent</sub> | 远程管理多台 Android 设备，结合 UI 自动化、流量观测和 Frida | <sub>2026-12-06</sub><br>[v10.15](https://github.com/firerpa/lamda/releases/tag/v10.15) | ![8,849 stars](https://img.shields.io/badge/%E2%98%85-8%2C849-f3c969?labelColor=30363d) |
| **[iOS MCP](https://github.com/witchan/ios-mcp)**<br><sub>MCP</sub> | 管理越狱 iOS 设备上的应用、文件、日志和输入 | <sub>2026-09-27</sub><br>[v1.2.8](https://github.com/witchan/ios-mcp/releases/tag/v1.2.8) | ![729 stars](https://img.shields.io/badge/%E2%98%85-729-f3c969?labelColor=30363d) |

## 浏览器自动化、流量与协议分析

> 浏览器会话管理、HTTP 代理与流量分析、离线抓包检查和 USB 设备协议推断。

### 浏览器自动化

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)**<br><sub>Agent / CLI</sub> | 从浏览器流量或 HAR 生成 Python、JS 或 TS API 客户端 | <sub>2026-12-28</sub><br>[v0.19.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0) | ![14,257 stars](https://img.shields.io/badge/%E2%98%85-14%2C257-f3c969?labelColor=30363d) |
| **[Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp)**<br><sub>MCP</sub> | 自动化浏览器操作，按会话隔离环境并配置代理 | <sub>2026-12-19</sub><br>[v2.8.1](https://github.com/whit3rabbit/camoufox-mcp/releases/tag/v2.8.1) | ![61 stars](https://img.shields.io/badge/%E2%98%85-61-f3c969?labelColor=30363d) |

### HTTP 代理与分析工作站

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp)**<br><sub>mitmproxy / MCP</sub> | 通过 MCP 搜索、检查和重放 mitmproxy 中的 HTTP(S) 流量 | <sub>2026-11-06</sub><br>[v0.8.0](https://github.com/snapspecter/mitmproxy-mcp/releases/tag/v0.8.0) | ![151 stars](https://img.shields.io/badge/%E2%98%85-151-f3c969?labelColor=30363d) |
| **[CipherBridge](https://github.com/CuriousLearnerDev/CipherBridge)**<br><sub>桌面工作站 / AI Agent</sub> | 把 App 或网页加密流量与 Burp 串联起来分析 | <sub>2026-11-15</sub><br>[5.0](https://github.com/CuriousLearnerDev/CipherBridge/releases/tag/5.0) | ![485 stars](https://img.shields.io/badge/%E2%98%85-485-f3c969?labelColor=30363d) |
| **[Anything Analyzer](https://github.com/Mouseww/anything-analyzer)**<br><sub>桌面工作站</sub> | 在同一个桌面工作站使用浏览器、代理和 Hook 分析协议 | <sub>2026-12-11</sub><br>[v3.7.2](https://github.com/Mouseww/anything-analyzer/releases/tag/v3.7.2) | ![4,014 stars](https://img.shields.io/badge/%E2%98%85-4%2C014-f3c969?labelColor=30363d) |

### 抓包与设备协议分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP)**<br><sub>tshark / MCP</sub> | 用 tshark 查询 PCAP 和 PCAPNG 抓包中的会话、协议字段与统计信息 | <sub>2026-12-19</sub><br>[v4.1.0](https://github.com/bx33661/Wireshark-MCP/releases/tag/v4.1.0) | ![455 stars](https://img.shields.io/badge/%E2%98%85-455-f3c969?labelColor=30363d) |
| **[usb-rea](https://github.com/emirmrkaljevic/usb-rea)**<br><sub>MCP / CLI</sub> | 从带操作标记的 USB 抓包推断设备协议，生成标注帧号的报告和 PyUSB 驱动草稿（Alpha） | <sub>2026-12-27</sub><br>[v0.7.30](https://github.com/emirmrkaljevic/usb-rea/releases/tag/v0.7.30) | ![1,733 stars](https://img.shields.io/badge/%E2%98%85-1%2C733-f3c969?labelColor=30363d) |

> usb-rea 的[验证记录](https://github.com/emirmrkaljevic/usb-rea/blob/main/docs/VALIDATION.md)覆盖模拟设备和部分实际抓包。相同的 USB 标识不保证协议一致，在硬件上使用前请核对生成的驱动。

## 基础逆向工具（非 AI）

> 以下基础工具覆盖反编译、调试、插桩、符号执行、流量分析和 JavaScript 运行环境。相关 AI 接口见对应生态分类。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)**<br><sub>反编译器 / 分析框架</sub> | 跨平台反编译原生二进制、恢复类型并运行无头脚本 | <sub>2026-12-23</sub><br>[Ghidra_12.2_build](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build) | ![104,202 stars](https://img.shields.io/badge/%E2%98%85-104%2C202-f3c969?labelColor=30363d) |
| **[jadx](https://github.com/skylot/jadx)**<br><sub>Android 反编译器</sub> | 把 APK/DEX 转成 Java 代码，查看交叉引用和资源 | <sub>2026-12-27</sub><br>[v1.5.7](https://github.com/skylot/jadx/releases/tag/v1.5.7) | ![52,497 stars](https://img.shields.io/badge/%E2%98%85-52%2C497-f3c969?labelColor=30363d) |
| **[Apktool](https://github.com/iBotPeaches/Apktool)**<br><sub>APK 解包 / 重建工具</sub> | 解包 APK 的资源与 Smali，检查或修改后重建 | <sub>2026-12-23</sub><br>[v3.0.3](https://github.com/iBotPeaches/Apktool/releases/tag/v3.0.3) | ![27,730 stars](https://img.shields.io/badge/%E2%98%85-27%2C730-f3c969?labelColor=30363d) |
| **[Frida](https://github.com/frida/frida)**<br><sub>动态插桩工具包</sub> | 在运行时观测应用行为、追踪函数并执行自定义插桩脚本 | <sub>2026-12-23</sub><br>[17.32.3](https://github.com/frida/frida/releases/tag/17.32.3) | ![23,358 stars](https://img.shields.io/badge/%E2%98%85-23%2C358-f3c969?labelColor=30363d) |
| **[ILSpy](https://github.com/icsharpcode/ILSpy)**<br><sub>.NET 反编译器</sub> | 浏览 .NET 程序集的类型与元数据，将方法反编译为 C# | <sub>2026-12-28</sub><br>[v11.3](https://github.com/icsharpcode/ILSpy/releases/tag/v11.3) | ![27,428 stars](https://img.shields.io/badge/%E2%98%85-27%2C428-f3c969?labelColor=30363d) |
| **[radare2](https://github.com/radareorg/radare2)**<br><sub>CLI / 分析框架</sub> | 在终端里反汇编、调试和脚本化分析二进制 | <sub>2026-12-27</sub><br>[6.2.6](https://github.com/radareorg/radare2/releases/tag/6.2.6) | ![25,747 stars](https://img.shields.io/badge/%E2%98%85-25%2C747-f3c969?labelColor=30363d) |
| **[x64dbg](https://github.com/x64dbg/x64dbg)**<br><sub>Windows 调试器</sub> | 调试 Windows x64/x86 用户态程序，查看断点、寄存器和内存 | <sub>2026-12-05</sub><br>[2026.05.27](https://github.com/x64dbg/x64dbg/releases/tag/2026.05.27) | ![50,723 stars](https://img.shields.io/badge/%E2%98%85-50%2C723-f3c969?labelColor=30363d) |
| **[angr](https://github.com/angr/angr)**<br><sub>二进制分析 / 符号执行框架</sub> | 恢复二进制控制流，用符号执行探索路径和求解约束 | <sub>2026-12-27</sub> | ![9,571 stars](https://img.shields.io/badge/%E2%98%85-9%2C571-f3c969?labelColor=30363d) |
| **[mitmproxy](https://github.com/mitmproxy/mitmproxy)**<br><sub>HTTP/HTTPS 代理</sub> | 交互式检查或重放 HTTP(S) 请求，用 Python 脚本扩展 | <sub>2026-12-28</sub><br>[v12.3.2](https://github.com/mitmproxy/mitmproxy/releases/tag/v12.3.2) | ![48,156 stars](https://img.shields.io/badge/%E2%98%85-48%2C156-f3c969?labelColor=30363d) |
| **[Rizin](https://github.com/rizinorg/rizin)**<br><sub>CLI / 分析框架</sub> | 用源于 radare2 的命令行框架反汇编、调试和集成分析脚本 | <sub>2026-12-27</sub><br>[v0.9.1](https://github.com/rizinorg/rizin/releases/tag/v0.9.1) | ![4,371 stars](https://img.shields.io/badge/%E2%98%85-4%2C371-f3c969?labelColor=30363d) |
| **[ruyijs](https://github.com/cutetailbud/ruyijs)**<br><sub>Python / Firefox 运行时</sub> | 在 Python 中调用 Firefox 引擎，运行并比较 JS 样本（AGPL-3.0，另有商业许可） | <sub>2026-12-26</sub><br>[v0.4.6](https://github.com/cutetailbud/ruyijs/releases/tag/v0.4.6) | ![1,851 stars](https://img.shields.io/badge/%E2%98%85-1%2C851-f3c969?labelColor=30363d) |
| **[wxapkg](https://github.com/wux1an/wxapkg)**<br><sub>桌面工具</sub> | 扫描、解密和解包微信小程序的 `.wxapkg` 文件 | <sub>2026-04-28</sub><br>[v2.0.0](https://github.com/wux1an/wxapkg/releases/tag/v2.0.0) | ![4,527 stars](https://img.shields.io/badge/%E2%98%85-4%2C527-f3c969?labelColor=30363d) |
| **[zhong-wechat-wmpf-debugger](https://github.com/netz888/zhong-wechat-wmpf-debugger)**<br><sub>调试工具</sub> | 在 Windows 上为微信小程序启用 F12 调试并连接 DevTools | <sub>2026-07-18</sub><br>[v1.3.0](https://github.com/netz888/zhong-wechat-wmpf-debugger/releases/tag/v1.3.0) | ![141 stars](https://img.shields.io/badge/%E2%98%85-141-f3c969?labelColor=30363d) |

## 观察中项目

> 以下项目在维护情况、版本兼容性、使用边界或与现有工具的重叠程度上仍需核实。试用时请留意所需环境和验证记录。

[Agent、分析引擎与工作站](#agent分析引擎与工作站) · [插件、调试器与类型恢复](#插件调试器与类型恢复) · [移动应用与设备分析](#移动应用与设备分析) · [流量与设备协议](#流量与设备协议) · [分析 Skill 与结果验证](#分析-skill-与结果验证)

### Agent、分析引擎与工作站

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[zword](https://github.com/sai2fast/zword)**<br><sub>Rust 分析引擎 / CLI / MCP</sub> | 在本地分析可执行文件和固件，向 Agent 返回函数、交叉引用与伪代码 | <sub>2026-12-26</sub><br>[v0.2.6](https://github.com/sai2fast/zword/releases/tag/v0.2.6) | ![7,003 stars](https://img.shields.io/badge/%E2%98%85-7%2C003-f3c969?labelColor=30363d) |
| **[Eleven](https://github.com/Zfinix/eleven)**<br><sub>桌面工作站 / ACP</sub> | 在桌面审阅 ACP Agent 的分析与修改建议，按函数比较两个版本 | <sub>2026-12-28</sub><br>[v0.1.16](https://github.com/Zfinix/eleven/releases/tag/v0.1.16) | ![1,106 stars](https://img.shields.io/badge/%E2%98%85-1%2C106-f3c969?labelColor=30363d) |
| **[Seep-Reverse-Lab](https://github.com/angusdevgo/Seep-Reverse-Lab)**<br><sub>工作站 / MCP / Skill</sub> | 统一管理 Android 和原生程序分析工具，记录调查与授权范围 | <sub>2026-12-22</sub><br>[v1.15.0](https://github.com/angusdevgo/Seep-Reverse-Lab/releases/tag/v1.15.0) | ![3,008 stars](https://img.shields.io/badge/%E2%98%85-3%2C008-f3c969?labelColor=30363d) |
| **[Binfera](https://github.com/Karib0u/binfera)**<br><sub>桌面工作站 / Web / CLI / MCP</sub> | 在本地分析 PE、ELF 或 Mach-O，查看 capa 规则命中和版本差异 | <sub>2026-12-17</sub><br>[v1.2.0](https://github.com/Karib0u/binfera/releases/tag/v1.2.0) | ![32 stars](https://img.shields.io/badge/%E2%98%85-32-f3c969?labelColor=30363d) |
| **[borer](https://github.com/borer-lol/borer)**<br><sub>桌面工作站 / CLI / MCP</sub> | 用 Rust 分析引擎反编译和模拟多架构函数（MCP 接口仍在迭代） | <sub>2026-12-28</sub><br>[v0.3.6](https://github.com/borer-lol/borer/releases/tag/v0.3.6) | ![62 stars](https://img.shields.io/badge/%E2%98%85-62-f3c969?labelColor=30363d) |
| **[ReverseAI](https://github.com/dagoSte/reverseai)**<br><sub>CLI / MCP</sub> | 在离线容器中检查原生程序、APK 或 JS 包，并将结论定位到文件字节 | <sub>2026-11-11</sub><br>[v0.9.0](https://github.com/dagoSte/reverseai/releases/tag/v0.9.0) | ![19 stars](https://img.shields.io/badge/%E2%98%85-19-f3c969?labelColor=30363d) |
| **[Marrow](https://github.com/utabk/marrow)**<br><sub>桌面工作站 / MCP 客户端</sub> | 在桌面查看 REA 的伪代码和函数图，并与 AI 共享会话（文档使用独立安装的 REA 6.8） | <sub>2026-11-04</sub><br>[v0.1.2](https://github.com/utabk/marrow/releases/tag/v0.1.2) | ![17 stars](https://img.shields.io/badge/%E2%98%85-17-f3c969?labelColor=30363d) |

### 插件、调试器与类型恢复

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[GhidraGPT](https://github.com/weirdmachine64/GhidraGPT)**<br><sub>Ghidra AI 插件</sub> | 在 Ghidra 中与多种模型对话，解释函数和建议符号名 | <sub>2026-07-22</sub><br>[v1.4.0](https://github.com/weirdmachine64/GhidraGPT/releases/tag/v1.4.0) | ![863 stars](https://img.shields.io/badge/%E2%98%85-863-f3c969?labelColor=30363d) |
| **[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)**<br><sub>Ghidra 插件 / MCP</sub> | 把 Ghidra 的反编译结果和函数信息提供给 AI 客户端 | <sub>2026-10-10</sub><br>[2.0](https://github.com/LaurieWired/GhidraMCP/releases/tag/2.0) | ![12,415 stars](https://img.shields.io/badge/%E2%98%85-12%2C415-f3c969?labelColor=30363d) |
| **[TypePatchLLM](https://github.com/Elfonie/TypePatchLLM)**<br><sub>本地模型 / Ghidra / MCP</sub> | 用本地模型推断类型、指针和结构体布局，在 Ghidra 中核对结果 | <sub>2026-12-14</sub><br>[v2.1.0](https://github.com/Elfonie/TypePatchLLM/releases/tag/v2.1.0) | ![223 stars](https://img.shields.io/badge/%E2%98%85-223-f3c969?labelColor=30363d) |
| **[IDAssist](https://github.com/symgraph/IDAssist)**<br><sub>IDA AI 插件 / MCP 客户端</sub> | 在 IDA 中用语义检索查找相关内容，并接入 AI Agent | <sub>2026-12-04</sub><br>[2.4.0](https://github.com/symgraph/IDAssist/releases/tag/2.4.0) | ![926 stars](https://img.shields.io/badge/%E2%98%85-926-f3c969?labelColor=30363d) |
| **[Diaphora MCP](https://github.com/xTeardx/diaphora-mcp)**<br><sub>IDA / Diaphora / MCP</sub> | 比较 IDA 数据库，匹配函数并查看调用图变化 | <sub>2026-12-10</sub><br>[v3.0.1](https://github.com/xTeardx/diaphora-mcp/releases/tag/v3.0.1) | ![21 stars](https://img.shields.io/badge/%E2%98%85-21-f3c969?labelColor=30363d) |
| **[ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp)**<br><sub>.NET 反编译器 / MCP</sub> | 用 ILSpy 检索托管 `.dll` 和 `.exe` 的类型并反编译方法 | <sub>2026-08-10</sub><br>[v1.0.3](https://github.com/bivex/ILSpy-Mcp/releases/tag/v1.0.3) | ![85 stars](https://img.shields.io/badge/%E2%98%85-85-f3c969?labelColor=30363d) |
| **[WinDbg MCP（第三方）](https://github.com/memoryforensics1/windbg-mcp)**<br><sub>WinDbg / MCP</sub> | 通过 MCP 接入 WinDbg 内核与用户态调试，覆盖 DbgEng 和 TTD | <sub>2026-10-07</sub> | ![50 stars](https://img.shields.io/badge/%E2%98%85-50-f3c969?labelColor=30363d) |

### 移动应用与设备分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[ReArk](https://github.com/lkimuk/ReArk)**<br><sub>桌面工作站 / Agent</sub> | 在桌面检查 HarmonyOS、Android 和 iOS 软件包及设备 | <sub>2026-12-08</sub><br>[v1.3.0](https://github.com/lkimuk/ReArk/releases/tag/v1.3.0) | ![1,086 stars](https://img.shields.io/badge/%E2%98%85-1%2C086-f3c969?labelColor=30363d) |
| **[DexDec](https://github.com/asLody/dexdec)**<br><sub>反编译器 / MCP / 桌面工作站</sub> | 按需反编译 APK/DEX 为 Java 或 Kotlin，并向 AI 共享界面上下文 | <sub>2026-08-25</sub><br>[v1.0.2](https://github.com/asLody/dexdec/releases/tag/v1.0.2) | ![150 stars](https://img.shields.io/badge/%E2%98%85-150-f3c969?labelColor=30363d) |
| **[apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server)**<br><sub>Apktool / MCP</sub> | 通过 MCP 解包和重建 APK，检查清单、资源和 Smali（关注未关闭的[路径遍历安全议题 #17](https://github.com/zinja-coder/apktool-mcp-server/issues/17)） | <sub>2026-07-02</sub><br>[V3.0.2](https://github.com/zinja-coder/apktool-mcp-server/releases/tag/V3.0.2) | ![727 stars](https://img.shields.io/badge/%E2%98%85-727-f3c969?labelColor=30363d) |
| **[VortexDBG](https://github.com/carlosadrianosj/VortexDBG)**<br><sub>Android 模拟器 / MCP</sub> | 脱离设备联合模拟 Android 原生库与 DEX/Java，查看 JNI 调用 | <sub>2026-07-16</sub> | ![14 stars](https://img.shields.io/badge/%E2%98%85-14-f3c969?labelColor=30363d) |
| **[droidsaw](https://github.com/droidsaw/droidsaw)**<br><sub>Android 反编译器 / MCP</sub> | 跨 DEX、Hermes 和 React Native 的 JS/Java 桥检查代码 | <sub>2026-06-11</sub> | ![43 stars](https://img.shields.io/badge/%E2%98%85-43-f3c969?labelColor=30363d) |
| **[frida-analykit](https://github.com/ZSA233/frida-analykit)**<br><sub>Frida 工具包 / MCP</sub> | 在 Android 上用 Frida 做运行时分析和 Hook，集中管理 Frida 版本（v2.1.4 限 `frida>=16.5.9,<18`） | <sub>2026-05-16</sub><br>[v2.1.4](https://github.com/ZSA233/frida-analykit/releases/tag/v2.1.4) | ![159 stars](https://img.shields.io/badge/%E2%98%85-159-f3c969?labelColor=30363d) |
| **[Cerberus RE](https://github.com/OwenPawling/cerberus-re-skill)**<br><sub>Skill / CLI / MCP</sub> | 关联 Apple 二进制的静态与运行时证据（动态分析需 macOS） | <sub>2026-08-30</sub> | ![228 stars](https://img.shields.io/badge/%E2%98%85-228-f3c969?labelColor=30363d) |
| **[Vesper](https://github.com/Wtrwx/vesper)**<br><sub>iOS / MCP / Skill</sub> | 结合 iOS 应用的静态分析和运行时观测，按任务接入 SSH、Frida 或 IDA | <sub>2026-10-25</sub> | ![97 stars](https://img.shields.io/badge/%E2%98%85-97-f3c969?labelColor=30363d) |

### 流量与设备协议

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Charles MCP Server](https://github.com/heizaheiza/Charles-mcp)**<br><sub>MCP</sub> | 通过 AI 客户端查询 Charles 实时流量和历史会话 | <sub>2026-06-23</sub><br>[v3.0.3](https://github.com/heizaheiza/Charles-mcp/releases/tag/v3.0.3) | ![338 stars](https://img.shields.io/badge/%E2%98%85-338-f3c969?labelColor=30363d) |
| **[CAN bus reverse engineering skills](https://github.com/CSS-Electronics/can-bus-reverse-engineering-skills)**<br><sub>CAN 总线 / Skill</sub> | 从 CAN 记录推断信号含义、比例和偏移，整理成 DBC 解码规则（示例使用 CANsub） | <sub>2026-12-18</sub> | ![273 stars](https://img.shields.io/badge/%E2%98%85-273-f3c969?labelColor=30363d) |

### 分析 Skill 与结果验证

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[leanrea](https://github.com/aicodeking/leanrea)**<br><sub>Skill</sub> | 直接用本地 CLI 初查 Electron、原生或 .NET 程序 | <sub>2026-10-17</sub> | ![5,623 stars](https://img.shields.io/badge/%E2%98%85-5%2C623-f3c969?labelColor=30363d) |
| **[Reverify](https://github.com/2akouwu/reverify)**<br><sub>MCP / CLI / 验证层</sub> | 用字节、指令和行为证据复核 AI 的二进制分析结论 | <sub>2026-09-07</sub><br>[v0.11.0](https://github.com/2akouwu/reverify/releases/tag/v0.11.0) | ![1,373 stars](https://img.shields.io/badge/%E2%98%85-1%2C373-f3c969?labelColor=30363d) |
| **[Traceglass](https://github.com/arhanali003/traceglass)**<br><sub>Skill</sub> | 追踪功能入口和输出，比较两版构建并标注源码位置（Beta） | <sub>2026-11-06</sub><br>[v0.2.0b1](https://github.com/arhanali003/traceglass/releases/tag/v0.2.0b1) | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |

## 相关资源与验证案例

| 资源 | 用途 |
| --- | --- |
| [awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | AI 逆向项目发现目录；评级基于 README 与安装检查，不代表源码安全或任务验证 |
| [awesome-reverse-engineering](https://github.com/morluto/awesome-reverse-engineering) | REA 作者整理的通用逆向工具与学习资源 |
| [awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | 按产品或协议查找已有的开源逆向实现。索引也包含未使用 AI 的项目 |
| [Awesome REA (AIshihzong)](https://github.com/AIshihzong/awesome-reverse-engineer-anything) | AI 逆向与重建案例列表；逐条按出处标注是否真的用了 REA，附按被替代软件查找的索引和 REA 对照实验汇总；标签依据引用来源，未复现 |
| [REA workflows](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/references/evidence-workflows.md) | REA 随附的证据整理、版本比较与重建工作流参考 |
| [DX-Ball 重建案例](https://github.com/N0zoM1z0/dx-ball) | 固定编译器与原程序差分验证记录；仍依赖原始资源及部分 CRT 对象，并有待验证行为 |
| [Reversed with AI](https://reversedwithai.com/) | AI 逆向项目案例目录；每条记录目标、模型和工具并链接原始来源，结果以项目自述为准，未独立复现 |
| [AgentRE-Bench](https://github.com/agentrebench/AgentRE-Bench) | 在限定的工具调用预算内，将 Agent 对 ELF 和 PE 文件的静态分析结果与已知答案比对 |

## 工具评估维度

| 维度 | 检查重点 |
| --- | --- |
| 工具形态 | MCP、Skill、插件、Agent、桌面应用或知识库；Skill 提供方法，其他形态负责连接或操作工具 |
| 分析能力 | 静态分析、动态分析、流量分析、设备控制、浏览器自动化、代码重建和报告生成 |
| 写操作 | 是否支持重命名、注释、断点、Hook、设备操作或浏览器状态修改；执行前备份分析数据库和测试环境 |
| 上下文占用 | 是否支持按需加载、搜索、摘要、分片读取和最小化返回 |
| 任务产物 | 是否保存请求与响应样本、Hook 脚本、调用链、关键代码、环境依赖、复现代码、失败记录、证据和报告 |
| 部署方式 | 本地桌面、无头服务、Docker、虚拟机、越狱或 Root 设备、浏览器扩展、IDE 插件 |
| 维护情况 | 默认分支最近提交的内容、作者维护声明、发行记录、Issue 响应、安装说明与版本兼容性 |
| 版本边界 | 稳定版、预发布版和默认分支的能力差异；原厂接口与第三方实现的兼容性及独有能力 |
| 验证证据 | CI 的测试范围、真实样本与设备结果、跳过或失败项、独立复现、尝试次数和模型预算；区分工具运行成功与任务完成 |
| 依赖与成本 | 上游许可证、商业软件版本、硬件和设备要求、部署及更新成本、模型调用和遥测的数据范围 |

### 维护与复核

「更新」列显示默认分支最近一次提交的 UTC 日期，有正式发行版时附版本链接。文档更新也会改变日期，请结合提交内容和作者公告判断维护情况。

约 60 天无实质更新时，先复查发行记录和兼容性。超过 120 天时比较同类工具，超过 180 天时优先评估是否转入观察或移除。评估成熟插件、基础工具和稀缺生态时，仍以实际可用性和独特用途为准。

评估热门新项目时，除了 Stars，还要检查源码、测试样本与独立验证结果。上游宣布暂停维护或仓库无法访问时，先检查迁移、改名和继任项目。

本列表收录不代表对项目安全性、稳定性或持续维护状态作出保证。

## 使用规范

本项目收录内容仅用于：

* 自有软件和自有系统分析；
* 获得明确授权的安全测试；
* 恶意软件研究；
* 数字取证；
* 互操作性研究；
* 教育和培训；
* CTF；
* 防御性安全研究。

请勿将相关工具用于：

* 未经授权访问他人系统；
* 绕过访问控制或付费限制；
* 窃取账号、凭证、Cookie 或个人数据；
* 批量滥用第三方服务；
* 破坏网站、应用或网络服务；
* 违反软件许可协议、法律法规或平台规则的活动。

使用者应自行确认目标系统的授权范围和所在地法律要求。

## 贡献指南

欢迎提交新的 AI 逆向工程项目。

项目至少满足以下条件之一：

* 提供逆向相关 MCP Server；
* 提供可复用的逆向 Skill；
* 将 AI 集成到逆向软件；
* 提供 AI 驱动的静态或动态分析能力；
* 提供浏览器、设备或抓包工具的 AI 接口；
* 提供完整的逆向 Agent 或工作站。

提交时请提供项目链接、形态和一句具体用途。更新和 Stars 两列可留空，定时任务会填入最近提交日期、最新版本和 Star 数。

```markdown
| **[项目名称](GitHub 仓库地址)**<br><sub>项目形态</sub> | 一句话说明它适合做什么 | | |
```

可补充说明：

* 支持的平台；
* 安装方式；
* 支持的 AI 客户端；
* 是否需要商业软件；
* 是否需要 Root 或越狱环境；
* License；
* 最近维护时间。

以下项目通常不收录：

* 没有源码或文档的项目；
* 仅有概念介绍、没有可运行实现的项目；
* 长期失效且没有替代价值的项目；
* 主要用于未授权攻击、账号窃取或恶意绕过的工具；
* 与 AI 或逆向工程关系较弱的普通自动化项目。

## Star

如果这份清单对你有帮助，欢迎 Star、Fork 或提交 Pull Request；也欢迎推荐新的 AI 逆向工程工具、MCP、Skill、插件和 Agent。

## License

本列表采用 [MIT License](LICENSE)。

项目列表中的各个工具拥有各自的许可证，使用前请查看对应仓库的 License 和使用说明。
