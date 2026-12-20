<div align="center">

# Awesome AI Reverse Engineering

AI 辅助逆向工程工具、MCP、Skill 与 Agent 清单

简体中文 | [English](README_EN.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

</div>

## 项目简介

Awesome AI Reverse Engineering 收集 AI 辅助逆向工具，覆盖 JavaScript 与 Web、二进制与原生程序、Android/iOS、浏览器自动化和流量分析。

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
- [浏览器自动化与流量分析](#浏览器自动化与流量分析)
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
| 反检测浏览器环境 | [Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp) |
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

### 二进制与原生程序

| 需求 | 推荐项目 |
| --- | --- |
| radare2 接入 AI Agent | [Radare2 MCP Server](https://github.com/radareorg/radare2-mcp) |
| Binary Ninja 6.0 AI 集成 | [Binary Ninja 内置 MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) |
| WinDbg 转储、用户态与内核调试 | [WinDbg 官方 MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) |
| x64dbg / x32dbg 动态调试 | [x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp) |
| Cheat Engine 内存分析 | [Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) |
| .NET 多程序集与版本差分 | [DecompilerServer](https://github.com/pardeike/DecompilerServer)（需 .NET 10） |
| .NET 程序反编译 | [ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp) |
| Python 代码反混淆与 AI 辅助分析 | [de4py](https://github.com/Fadi002/de4py) |
| 多工具二进制自动化平台 | [revula](https://github.com/president-xd/revula) |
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
| Android Frida 动态插桩 | [frida-analykit](https://github.com/ZSA233/frida-analykit)（v2.1.4；`frida>=16.5.9,<18`，须验证目标设备） |

### 流量与协议

| 需求 | 推荐项目 |
| --- | --- |
| mitmproxy 流量检查、修改与重放 | [mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp) |
| 一体化协议分析工作站 | [Anything Analyzer](https://github.com/Mouseww/anything-analyzer) |

## 原厂接口参考

| 接口 | 能力与版本要求 | 选型限制 |
| --- | --- | --- |
| [Binary Ninja 内置 MCP](https://binary.ninja/2026/09/03/binary-ninja-6.0-krypton.html) | 6.0 起提供 GUI MCP，包含 Free 版；无头 MCP 使用 stdio | 无头版本随 macOS/Linux Commercial、Ultimate 提供；原生 Windows 安装包尚不包含无头二进制，可使用 GUI 接口或 Linux/WSL |
| [WinDbg 官方 MCP](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/set-up-windbg-mcp) | WinDbg 1.2610.1001.0+；连接活动调试会话，支持转储、实时目标和 TTD | 正式支持 VS Code Copilot、Copilot CLI；其他客户端的兼容性和 MCP sampling 保护需另行核对。[Diagnostician](https://github.com/microsoft/win-dev-skills/tree/main/plugins/windbg)提供调查流程；与观察区第三方 WinDbg MCP 为不同实现 |
| [JEB 内置 MCP Server](https://pnfsoftware.com/jeb/manual/mcp/) | GUI；5.41 起支持 `-c --mcp` 无头模式；5.47 增加 APK 分析，5.48 增加 DEX 字节码写入和异步脚本 | 需相应 JEB 许可证；比较第三方插件时应核对独有能力。[版本记录](https://pnfsoftware.com/jeb/changelog) |

## JavaScript 与 Web 逆向

> JavaScript 运行时调试、请求链定位、Hook、混淆还原、WASM、协议分析和本地算法复现。

### 综合型 MCP

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[jshookmcp](https://github.com/vmoranv/jshookmcp)**<br><sub>MCP</sub> | 综合分析网页 JS、WASM 和网络流量，支持 CDP 与 AST 变换 | <sub>2026-12-20</sub><br>[release-0.4.6](https://github.com/vmoranv/jshookmcp/releases/tag/release-0.4.6) | ![2,177 stars](https://img.shields.io/badge/%E2%98%85-2%2C177-f3c969?labelColor=30363d) |
| **[JS Reverse MCP](https://github.com/zhizhuodemao/js-reverse-mcp)**<br><sub>MCP</sub> | 在真实浏览器里定位请求参数、Cookie 和调用链 | <sub>2026-12-16</sub><br>[v5.0.0](https://github.com/zhizhuodemao/js-reverse-mcp/releases/tag/v5.0.0) | ![3,157 stars](https://img.shields.io/badge/%E2%98%85-3%2C157-f3c969?labelColor=30363d) |
| **[JSReverser-MCP](https://github.com/NoOne-hub/JSReverser-MCP)**<br><sub>MCP / 工作流</sub> | 采集网页运行时证据，并按固定流程在本地复现 | <sub>2026-05-31</sub><br>[v2.0.4](https://github.com/NoOne-hub/JSReverser-MCP/releases/tag/v2.0.4) | ![1,071 stars](https://img.shields.io/badge/%E2%98%85-1%2C071-f3c969?labelColor=30363d) |
| [ReMynd](https://remyndai.com) | 为你的 Mac 和 AI Agent 打造的本地照相记忆桌面应用。 | - | - |

### JS 逆向 Skill

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[hello_js_reverse_skill](https://github.com/WhiteNightShadow/hello_js_reverse_skill)**<br><sub>Skill</sub> | 串联网络捕获、源码定位和 JS 算法还原 | <sub>2026-12-18</sub><br>[v3.20.0](https://github.com/WhiteNightShadow/hello_js_reverse_skill/releases/tag/v3.20.0) | ![1,477 stars](https://img.shields.io/badge/%E2%98%85-1%2C477-f3c969?labelColor=30363d) |
| **[js-reverse-automation--skill](https://github.com/Fausto-404/js-reverse-automation--skill)**<br><sub>Skill</sub> | 把浏览器里的加解密函数封装成可调用接口 | <sub>2026-10-10</sub><br>[v2.2](https://github.com/Fausto-404/js-reverse-automation--skill/releases/tag/v2.2) | ![623 stars](https://img.shields.io/badge/%E2%98%85-623-f3c969?labelColor=30363d) |
| **[xbsReverseSkill](https://github.com/lwjjike/xbsReverseSkill)**<br><sub>Skill 套件</sub> | 按任务组合 AST 分析、协议分析和浏览器环境模拟 | <sub>2026-07-21</sub><br>[v1.0.0](https://github.com/lwjjike/xbsReverseSkill/releases/tag/v1.0.0) | ![398 stars](https://img.shields.io/badge/%E2%98%85-398-f3c969?labelColor=30363d) |

### 定制浏览器与引擎级分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Firefox-Reverse](https://github.com/WhiteNightShadow/firefox-reverse)**<br><sub>定制浏览器 / Agent</sub> | 在 Firefox 引擎层追踪 JS、JSVMP 和 WASM 执行 | <sub>2026-11-24</sub><br>[v0.27.2](https://github.com/WhiteNightShadow/firefox-reverse/releases/tag/v0.27.2) | ![1,099 stars](https://img.shields.io/badge/%E2%98%85-1%2C099-f3c969?labelColor=30363d) |

## IDA Pro 生态

> IDA Pro 的 MCP 服务、数据导出工具、内置 AI 插件以及多实例分析接口。

> [IDA Pro MCP 上游](https://github.com/mrexodia/ida-pro-mcp#installation-gui)已推荐 Hex-Rays 官方实现，并计划弃用旧 GUI MCP 插件；继续使用该项目时，上游建议改用 `idalib-mcp`。官方实现要求 IDA 9.4+、idalib 和 Python 3.11+；旧版 IDA 的兼容性应按具体发布版与安装方式核对。[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs#install) 的版本与 IDA 对应，v9.5.x 需要正式版 IDA 9.5，不能直接套用到旧版或 9.5 beta。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Hex-Rays IDA MCP](https://github.com/HexRaysSA/ida-mcp)**<br><sub>IDA 插件 / MCP</sub> | 用 Hex-Rays 官方 MCP 协调 GUI 与无头 IDA，共享分析数据库 | <sub>2026-12-07</sub><br>[v20261207.0.1](https://github.com/HexRaysSA/ida-mcp/releases/tag/v20261207.0.1) | ![1,839 stars](https://img.shields.io/badge/%E2%98%85-1%2C839-f3c969?labelColor=30363d) |
| **[IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp)**<br><sub>MCP / idalib</sub> | 用 `idalib-mcp` 做反编译、交叉引用查询和符号整理 | <sub>2026-12-02</sub><br>[1.4.0](https://github.com/mrexodia/ida-pro-mcp/releases/tag/1.4.0) | ![13,816 stars](https://img.shields.io/badge/%E2%98%85-13%2C816-f3c969?labelColor=30363d) |
| **[IDASQL](https://github.com/allthingsida/idasql)**<br><sub>IDA 插件 / CLI / HTTP / MCP</sub> | 通过 SQL 查询函数、类型和交叉引用，并修改当前 IDA 数据库 | <sub>2026-12-14</sub><br>[v0.0.21](https://github.com/allthingsida/idasql/releases/tag/v0.0.21) | ![487 stars](https://img.shields.io/badge/%E2%98%85-487-f3c969?labelColor=30363d) |
| **[IDA-NO-MCP](https://github.com/P4nda0s/IDA-NO-MCP)**<br><sub>IDA 插件 / 导出工具</sub> | 批量导出 IDA 分析结果，交给 AI 编码工具建立索引 | <sub>2026-07-26</sub> | ![2,096 stars](https://img.shields.io/badge/%E2%98%85-2%2C096-f3c969?labelColor=30363d) |
| **[Gepetto](https://github.com/JusticeRage/Gepetto)**<br><sub>IDA AI 插件</sub> | 在 IDA 中调用本地或云端模型解释函数、建议命名 | <sub>2026-08-15</sub><br>[v1.5.1](https://github.com/JusticeRage/Gepetto/releases/tag/v1.5.1) | ![3,500 stars](https://img.shields.io/badge/%E2%98%85-3%2C500-f3c969?labelColor=30363d) |
| **[ida-mcp-rs](https://github.com/blacktop/ida-mcp-rs)**<br><sub>MCP</sub> | 在服务器或流水线中运行无头 IDA 分析 | <sub>2026-12-14</sub><br>[v9.5.4](https://github.com/blacktop/ida-mcp-rs/releases/tag/v9.5.4) | ![927 stars](https://img.shields.io/badge/%E2%98%85-927-f3c969?labelColor=30363d) |
| **[ida-multi-mcp](https://github.com/MeroZemory/ida-multi-mcp)**<br><sub>IDA 插件 / MCP</sub> | 通过一个端点并行分析多份二进制，比较跨样本函数 | <sub>2026-12-12</sub> | ![482 stars](https://img.shields.io/badge/%E2%98%85-482-f3c969?labelColor=30363d) |

> IDASQL 需 IDA Pro 9.2–9.5 及对应版本的构建；无头模式使用 idalib，伪代码功能需 Hex-Rays 反编译器。SQL 虚拟表直接操作当前 IDA 数据库，修改会立即反映在 IDA 中。

## Ghidra 生态

> Ghidra 的 MCP 服务、原生扩展、内置 AI 插件、无头自动化接口以及以 Ghidra 为分析后端的 Agent。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra MCP Server](https://github.com/bethington/ghidra-mcp)**<br><sub>Ghidra 插件 / MCP</sub> | 在 Ghidra GUI 或无头模式中批量分析，查看 P-code 和调试数据 | <sub>2026-12-15</sub><br>[v7.2.0](https://github.com/bethington/ghidra-mcp/releases/tag/v7.2.0) | ![6,534 stars](https://img.shields.io/badge/%E2%98%85-6%2C534-f3c969?labelColor=30363d) |
| **[auto-re-agent](https://github.com/Dryxio/reagent)**<br><sub>Agent / Ghidra 后端</sub> | 从反编译结果重建 C/C++ 函数，并用构建测试核对行为 | <sub>2026-09-09</sub><br>[v0.4.0](https://github.com/Dryxio/reagent/releases/tag/v0.4.0) | ![2,497 stars](https://img.shields.io/badge/%E2%98%85-2%2C497-f3c969?labelColor=30363d) |
| **[reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant)**<br><sub>Ghidra 插件 / MCP</sub> | 通过 MCP 查看 Ghidra 反编译结果、整理类型和注释 | <sub>2026-12-11</sub><br>[v7.3.2](https://github.com/cyberkaida/reverse-engineering-assistant/releases/tag/v7.3.2) | ![1,016 stars](https://img.shields.io/badge/%E2%98%85-1%2C016-f3c969?labelColor=30363d) |
| **[GhidrAssistMCP](https://github.com/symgraph/GhidrAssistMCP)**<br><sub>Ghidra 原生扩展 / MCP</sub> | 在 Ghidra 进程内提供实时分析和 Agent 工具调用 | <sub>2026-11-23</sub><br>[3.1.0](https://github.com/symgraph/GhidrAssistMCP/releases/tag/3.1.0) | ![829 stars](https://img.shields.io/badge/%E2%98%85-829-f3c969?labelColor=30363d) |
| **[GhidraGPT](https://github.com/weirdmachine64/GhidraGPT)**<br><sub>Ghidra AI 插件</sub> | 在 Ghidra 中与多种模型对话，解释函数和建议符号名 | <sub>2026-07-22</sub><br>[v1.4.0](https://github.com/weirdmachine64/GhidraGPT/releases/tag/v1.4.0) | ![859 stars](https://img.shields.io/badge/%E2%98%85-859-f3c969?labelColor=30363d) |
| **[PyGhidra-MCP](https://github.com/clearbluejar/pyghidra-mcp)**<br><sub>CLI / MCP</sub> | 用 PyGhidra 编写无头分析脚本，也可共享 GUI 分析状态 | <sub>2026-12-18</sub><br>[v0.3.0](https://github.com/clearbluejar/pyghidra-mcp/releases/tag/v0.3.0) | ![477 stars](https://img.shields.io/badge/%E2%98%85-477-f3c969?labelColor=30363d) |
| **[OGhidra](https://github.com/llnl/OGhidra)**<br><sub>Ghidra 插件 / Agent</sub> | 在 Ghidra 内用自然语言查询分析结果并构建知识图谱 | <sub>2026-12-08</sub> | ![475 stars](https://img.shields.io/badge/%E2%98%85-475-f3c969?labelColor=30363d) |

## 二进制与原生程序逆向

> radare2、Binary Ninja、动态调试器、内存分析工具以及跨工具逆向 Agent。

### radare2 生态

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Radare2 MCP Server](https://github.com/radareorg/radare2-mcp)**<br><sub>radare2 插件 / MCP</sub> | 把本地或远程 radare2 会话接入 Agent，支持无头和只读分析 | <sub>2026-12-09</sub><br>[1.9.0](https://github.com/radareorg/radare2-mcp/releases/tag/1.9.0) | ![402 stars](https://img.shields.io/badge/%E2%98%85-402-f3c969?labelColor=30363d) |
| **[r2ai](https://github.com/radareorg/r2ai)**<br><sub>radare2 AI 插件</sub> | 在 radare2 中用本地或云端模型解释、命名和辅助反编译 | <sub>2026-12-18</sub><br>[1.5.4](https://github.com/radareorg/r2ai/releases/tag/1.5.4) | ![556 stars](https://img.shields.io/badge/%E2%98%85-556-f3c969?labelColor=30363d) |

### Python 逆向与反混淆

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[de4py](https://github.com/Fadi002/de4py)**<br><sub>Python 反混淆工具 / AI</sub> | 分析混淆或打包后的 Python 程序，结合行为监控和 Ollama | <sub>2026-12-03</sub><br>[v3.3.2-stable](https://github.com/Fadi002/de4py/releases/tag/v3.3.2-stable) | ![1,020 stars](https://img.shields.io/badge/%E2%98%85-1%2C020-f3c969?labelColor=30363d) |

### .NET 与二进制对比

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[DecompilerServer](https://github.com/pardeike/DecompilerServer)**<br><sub>MCP / Skill</sub> | 比较多个 .NET 程序集的结构与方法，覆盖 Unity 托管代码（需 .NET 10） | <sub>2026-11-22</sub><br>[v1.5.0](https://github.com/pardeike/DecompilerServer/releases/tag/v1.5.0) | ![137 stars](https://img.shields.io/badge/%E2%98%85-137-f3c969?labelColor=30363d) |
| **[ILSpy-Mcp](https://github.com/bivex/ILSpy-Mcp)**<br><sub>.NET 反编译器 / MCP</sub> | 用 ILSpy 检索托管 `.dll` 和 `.exe` 的类型并反编译方法 | <sub>2026-08-10</sub><br>[v1.0.3](https://github.com/bivex/ILSpy-Mcp/releases/tag/v1.0.3) | ![81 stars](https://img.shields.io/badge/%E2%98%85-81-f3c969?labelColor=30363d) |

### 动态调试与内存分析

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Cheat Engine MCP Bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge)**<br><sub>Cheat Engine 桥接 / MCP</sub> | 通过 Cheat Engine 扫描进程内存、跟踪指针链并恢复结构 | <sub>2026-08-14</sub> | ![1,930 stars](https://img.shields.io/badge/%E2%98%85-1%2C930-f3c969?labelColor=30363d) |
| **[x64dbg-mcp](https://github.com/SetsunaYukiOvO/x64dbg-mcp)**<br><sub>x64dbg 插件 / MCP</sub> | 在 x64dbg 或 x32dbg 中设置断点、查看寄存器和内存 | <sub>2026-10-28</sub><br>[v1.0.12](https://github.com/SetsunaYukiOvO/x64dbg-mcp/releases/tag/v1.0.12) | ![564 stars](https://img.shields.io/badge/%E2%98%85-564-f3c969?labelColor=30363d) |

### 其他逆向软件集成

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Rikugan](https://github.com/buzzer-re/Rikugan)**<br><sub>Agent / 插件</sub> | 在 IDA 或 Binary Ninja 界面里连续对话分析 | <sub>2026-11-27</sub><br>[v2.0.0](https://github.com/buzzer-re/Rikugan/releases/tag/v2.0.0) | ![718 stars](https://img.shields.io/badge/%E2%98%85-718-f3c969?labelColor=30363d) |

## 通用 Agent、平台与知识库

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-skill](https://github.com/zhaoxuya520/reverse-skill)**<br><sub>Skill / Router</sub> | 为授权安全研究挑选工具、串联分析步骤并生成报告 | <sub>2026-11-14</sub><br>[v1.0.1](https://github.com/zhaoxuya520/reverse-skill/releases/tag/v1.0.1) | ![46,609 stars](https://img.shields.io/badge/%E2%98%85-46%2C609-f3c969?labelColor=30363d) |
| **[HexGraph](https://github.com/branover/hexgraph)**<br><sub>本地工作站 / Agent / MCP</sub> | 集中管理二进制和固件研究的反编译结果、验证证据和笔记 | <sub>2026-08-15</sub><br>[hexgraph-v0.9.0](https://github.com/branover/hexgraph/releases/tag/hexgraph-v0.9.0) | ![22 stars](https://img.shields.io/badge/%E2%98%85-22-f3c969?labelColor=30363d) |
| **[revula](https://github.com/president-xd/revula)**<br><sub>MCP 平台</sub> | 在一个 MCP 后端编排静态分析、动态调试和批处理 | <sub>2026-08-16</sub> | ![93 stars](https://img.shields.io/badge/%E2%98%85-93-f3c969?labelColor=30363d) |
| **[REA](https://github.com/morluto/rea)**<br><sub>Agent / CLI / MCP / Skill</sub> | 在本地调查原生、Electron 或 .NET 应用，保存证据并比较版本 | <sub>2026-12-20</sub><br>[rea-agents-7.2.0](https://github.com/morluto/rea/releases/tag/rea-agents-7.2.0) | ![505,056 stars](https://img.shields.io/badge/%E2%98%85-505%2C056-f3c969?labelColor=30363d) |
| **[Reversecore MCP](https://github.com/sjkim1127/Reversecore_MCP)**<br><sub>MCP 平台</sub> | 串联 radare2、YARA、Volatility 等工具，汇总分析和取证结果 | <sub>2026-12-15</sub><br>[v3.2.1](https://github.com/sjkim1127/Reversecore_MCP/releases/tag/v3.2.1) | ![230 stars](https://img.shields.io/badge/%E2%98%85-230-f3c969?labelColor=30363d) |

## Android 与 iOS 安全分析

> APK 反编译、API 提取、动态插桩、设备管理、流量分析和移动安全知识库。

### Android 静态分析与反编译

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Android Reverse Engineering Skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill)**<br><sub>Skill</sub> | 从 Android 应用定位 Retrofit、OkHttp 接口和调用链 | <sub>2026-12-15</sub><br>[v1.9.1](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/releases/tag/v1.9.1) | ![8,946 stars](https://img.shields.io/badge/%E2%98%85-8%2C946-f3c969?labelColor=30363d) |
| **[jadx-headless-mcp](https://github.com/1013503897/jadx-headless-mcp)**<br><sub>JVM / MCP</sub> | 无 GUI 地读取 APK/DEX 源码、资源和交叉引用 | <sub>2026-12-17</sub><br>[v0.9.0](https://github.com/1013503897/jadx-headless-mcp/releases/tag/v0.9.0) | ![204 stars](https://img.shields.io/badge/%E2%98%85-204-f3c969?labelColor=30363d) |
| **[JADX-AI-MCP](https://github.com/zinja-coder/jadx-ai-mcp)**<br><sub>JADX 插件 / MCP</sub> | 在 JADX 界面中结合上下文阅读和审查 APK 代码 | <sub>2026-12-01</sub><br>[v6.5.0](https://github.com/zinja-coder/jadx-ai-mcp/releases/tag/v6.5.0) | ![3,113 stars](https://img.shields.io/badge/%E2%98%85-3%2C113-f3c969?labelColor=30363d) |
| **[apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server)**<br><sub>Apktool / MCP</sub> | 通过 MCP 解包和重建 APK，检查清单、资源和 Smali | <sub>2026-07-02</sub><br>[V3.0.2](https://github.com/zinja-coder/apktool-mcp-server/releases/tag/V3.0.2) | ![725 stars](https://img.shields.io/badge/%E2%98%85-725-f3c969?labelColor=30363d) |
| **[SOMCP](https://github.com/bilieebiliee1-design/SOMCP)**<br><sub>原生 SO / MCP</sub> | 在 Android 设备上分析原生 SO，查看 ELF 结构和反汇编 | <sub>2026-12-09</sub><br>[v1.0.23](https://github.com/bilieebiliee1-design/SOMCP/releases/tag/v1.0.23) | ![231 stars](https://img.shields.io/badge/%E2%98%85-231-f3c969?labelColor=30363d) |

### 动态插桩与设备控制

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[FIRERPA](https://github.com/firerpa/lamda)**<br><sub>Android 平台 / MCP / Agent</sub> | 远程管理多台 Android 设备，结合 UI 自动化、流量观测和 Frida | <sub>2026-12-06</sub><br>[v10.15](https://github.com/firerpa/lamda/releases/tag/v10.15) | ![8,837 stars](https://img.shields.io/badge/%E2%98%85-8%2C837-f3c969?labelColor=30363d) |
| **[frida-analykit](https://github.com/ZSA233/frida-analykit)**<br><sub>Frida 工具包 / MCP</sub> | 在 Android 上用 Frida 做运行时分析和 Hook，集中管理 Frida 版本 | <sub>2026-05-16</sub><br>[v2.1.4](https://github.com/ZSA233/frida-analykit/releases/tag/v2.1.4) | ![158 stars](https://img.shields.io/badge/%E2%98%85-158-f3c969?labelColor=30363d) |
| **[iOS MCP](https://github.com/witchan/ios-mcp)**<br><sub>MCP</sub> | 管理越狱 iOS 设备上的应用、文件、日志和输入 | <sub>2026-09-27</sub><br>[v1.2.8](https://github.com/witchan/ios-mcp/releases/tag/v1.2.8) | ![726 stars](https://img.shields.io/badge/%E2%98%85-726-f3c969?labelColor=30363d) |

## 浏览器自动化与流量分析

> 浏览器控制、反检测环境、代理抓包、协议分析和一体化逆向工作站。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)**<br><sub>Agent / CLI</sub> | 从浏览器流量或 HAR 生成 Python、JS 或 TS API 客户端 | <sub>2026-12-19</sub><br>[v0.17.0](https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.17.0) | ![6,203 stars](https://img.shields.io/badge/%E2%98%85-6%2C203-f3c969?labelColor=30363d) |
| **[Camoufox MCP Server](https://github.com/whit3rabbit/camoufox-mcp)**<br><sub>MCP</sub> | 自动化浏览器操作，按会话隔离环境并配置指纹与代理 | <sub>2026-12-19</sub><br>[v2.8.1](https://github.com/whit3rabbit/camoufox-mcp/releases/tag/v2.8.1) | ![61 stars](https://img.shields.io/badge/%E2%98%85-61-f3c969?labelColor=30363d) |
| **[mitmproxy-mcp](https://github.com/snapspecter/mitmproxy-mcp)**<br><sub>mitmproxy / MCP</sub> | 通过 MCP 搜索、检查和重放 mitmproxy 中的 HTTP(S) 流量 | <sub>2026-11-06</sub><br>[v0.8.0](https://github.com/snapspecter/mitmproxy-mcp/releases/tag/v0.8.0) | ![149 stars](https://img.shields.io/badge/%E2%98%85-149-f3c969?labelColor=30363d) |
| **[CipherBridge](https://github.com/CuriousLearnerDev/CipherBridge)**<br><sub>桌面工作站 / AI Agent</sub> | 把 App 或网页加密流量与 Burp 串联起来分析 | <sub>2026-11-15</sub><br>[5.0](https://github.com/CuriousLearnerDev/CipherBridge/releases/tag/5.0) | ![481 stars](https://img.shields.io/badge/%E2%98%85-481-f3c969?labelColor=30363d) |
| **[Anything Analyzer](https://github.com/Mouseww/anything-analyzer)**<br><sub>桌面工作站</sub> | 在同一个桌面工作站使用浏览器、代理和 Hook 分析协议 | <sub>2026-12-11</sub><br>[v3.7.2](https://github.com/Mouseww/anything-analyzer/releases/tag/v3.7.2) | ![3,994 stars](https://img.shields.io/badge/%E2%98%85-3%2C994-f3c969?labelColor=30363d) |

## 基础逆向工具（非 AI）

> 以下为反编译、调试、插桩、符号执行与流量分析的基础工具，不计入正式 AI 项目；相关 AI 接口见对应生态分类。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[Ghidra](https://github.com/NationalSecurityAgency/ghidra)**<br><sub>反编译器 / 分析框架</sub> | 跨平台反编译原生二进制、恢复类型并运行无头脚本 | <sub>2026-12-17</sub><br>[Ghidra_12.2_build](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build) | ![103,515 stars](https://img.shields.io/badge/%E2%98%85-103%2C515-f3c969?labelColor=30363d) |
| **[jadx](https://github.com/skylot/jadx)**<br><sub>Android 反编译器</sub> | 把 APK/DEX 转成 Java 代码，查看交叉引用和资源 | <sub>2026-12-14</sub><br>[v1.5.7](https://github.com/skylot/jadx/releases/tag/v1.5.7) | ![52,400 stars](https://img.shields.io/badge/%E2%98%85-52%2C400-f3c969?labelColor=30363d) |
| **[Apktool](https://github.com/iBotPeaches/Apktool)**<br><sub>APK 解包 / 重建工具</sub> | 解包 APK 的资源与 Smali，检查或修改后重建 | <sub>2026-12-14</sub><br>[v3.0.3](https://github.com/iBotPeaches/Apktool/releases/tag/v3.0.3) | ![27,659 stars](https://img.shields.io/badge/%E2%98%85-27%2C659-f3c969?labelColor=30363d) |
| **[Frida](https://github.com/frida/frida)**<br><sub>动态插桩工具包</sub> | 在运行时观测应用行为、追踪函数并执行自定义插桩脚本 | <sub>2026-12-16</sub><br>[17.32.1](https://github.com/frida/frida/releases/tag/17.32.1) | ![23,288 stars](https://img.shields.io/badge/%E2%98%85-23%2C288-f3c969?labelColor=30363d) |
| **[ILSpy](https://github.com/icsharpcode/ILSpy)**<br><sub>.NET 反编译器</sub> | 浏览 .NET 程序集的类型与元数据，将方法反编译为 C# | <sub>2026-12-19</sub><br>[v11.3](https://github.com/icsharpcode/ILSpy/releases/tag/v11.3) | ![27,364 stars](https://img.shields.io/badge/%E2%98%85-27%2C364-f3c969?labelColor=30363d) |
| **[radare2](https://github.com/radareorg/radare2)**<br><sub>CLI / 分析框架</sub> | 在终端里反汇编、调试和脚本化分析二进制 | <sub>2026-12-20</sub><br>[6.2.6](https://github.com/radareorg/radare2/releases/tag/6.2.6) | ![25,688 stars](https://img.shields.io/badge/%E2%98%85-25%2C688-f3c969?labelColor=30363d) |
| **[x64dbg](https://github.com/x64dbg/x64dbg)**<br><sub>Windows 调试器</sub> | 调试 Windows x64/x86 用户态程序，查看断点、寄存器和内存 | <sub>2026-12-05</sub><br>[2026.05.27](https://github.com/x64dbg/x64dbg/releases/tag/2026.05.27) | ![50,640 stars](https://img.shields.io/badge/%E2%98%85-50%2C640-f3c969?labelColor=30363d) |
| **[angr](https://github.com/angr/angr)**<br><sub>二进制分析 / 符号执行框架</sub> | 恢复二进制控制流，用符号执行探索路径和求解约束 | <sub>2026-12-19</sub> | ![9,543 stars](https://img.shields.io/badge/%E2%98%85-9%2C543-f3c969?labelColor=30363d) |
| **[mitmproxy](https://github.com/mitmproxy/mitmproxy)**<br><sub>HTTP/HTTPS 代理</sub> | 交互式检查或重放 HTTP(S) 请求，用 Python 脚本扩展 | <sub>2026-12-18</sub><br>[v12.3.2](https://github.com/mitmproxy/mitmproxy/releases/tag/v12.3.2) | ![47,784 stars](https://img.shields.io/badge/%E2%98%85-47%2C784-f3c969?labelColor=30363d) |
| **[Rizin](https://github.com/rizinorg/rizin)**<br><sub>CLI / 分析框架</sub> | 用源于 radare2 的命令行框架反汇编、调试和集成分析脚本 | <sub>2026-12-19</sub><br>[v0.9.1](https://github.com/rizinorg/rizin/releases/tag/v0.9.1) | ![4,333 stars](https://img.shields.io/badge/%E2%98%85-4%2C333-f3c969?labelColor=30363d) |
| **[wxapkg](https://github.com/wux1an/wxapkg)**<br><sub>桌面工具</sub> | 扫描、解密和解包微信小程序的 `.wxapkg` 文件 | <sub>2026-04-28</sub><br>[v2.0.0](https://github.com/wux1an/wxapkg/releases/tag/v2.0.0) | ![4,490 stars](https://img.shields.io/badge/%E2%98%85-4%2C490-f3c969?labelColor=30363d) |
| **[zhong-wechat-wmpf-debugger](https://github.com/netz888/zhong-wechat-wmpf-debugger)**<br><sub>调试工具</sub> | 在 Windows 上为微信小程序启用 F12 调试并连接 DevTools | <sub>2026-07-18</sub><br>[v1.3.0](https://github.com/netz888/zhong-wechat-wmpf-debugger/releases/tag/v1.3.0) | ![139 stars](https://img.shields.io/badge/%E2%98%85-139-f3c969?labelColor=30363d) |

## 观察中项目

> 以下项目与清单主题高度相关，但仍需观察维护持续性、成熟度、使用边界或与现有项目的重叠程度。列入观察区不代表不推荐试用。

| 项目 | 用途 | 更新 | Stars |
| :--- | :--- | :--- | :---: |
| **[ReArk](https://github.com/lkimuk/ReArk)**<br><sub>桌面工作站 / Agent</sub> | 在桌面检查 HarmonyOS、Android 和 iOS 软件包及设备 | <sub>2026-12-08</sub><br>[v1.3.0](https://github.com/lkimuk/ReArk/releases/tag/v1.3.0) | ![1,075 stars](https://img.shields.io/badge/%E2%98%85-1%2C075-f3c969?labelColor=30363d) |
| **[DexDec](https://github.com/asLody/dexdec)**<br><sub>反编译器 / MCP / 桌面工作站</sub> | 按需反编译 APK/DEX 为 Java 或 Kotlin，并向 AI 共享界面上下文 | <sub>2026-08-25</sub><br>[v1.0.2](https://github.com/asLody/dexdec/releases/tag/v1.0.2) | ![144 stars](https://img.shields.io/badge/%E2%98%85-144-f3c969?labelColor=30363d) |
| **[IDAssist](https://github.com/symgraph/IDAssist)**<br><sub>IDA AI 插件 / MCP 客户端</sub> | 在 IDA 中用语义检索查找相关内容，并接入 AI Agent | <sub>2026-12-04</sub><br>[2.4.0](https://github.com/symgraph/IDAssist/releases/tag/2.4.0) | ![922 stars](https://img.shields.io/badge/%E2%98%85-922-f3c969?labelColor=30363d) |
| **[Cerberus RE](https://github.com/OwenPawl/cerberus-re-skill)**<br><sub>Skill / CLI / MCP</sub> | 关联 Apple 二进制的静态与运行时证据（动态分析需 macOS） | <sub>2026-08-30</sub> | ![225 stars](https://img.shields.io/badge/%E2%98%85-225-f3c969?labelColor=30363d) |
| **[leanrea](https://github.com/aicodeking/leanrea)**<br><sub>Skill</sub> | 直接用本地 CLI 初查 Electron、原生或 .NET 程序 | <sub>2026-10-17</sub> | ![5,578 stars](https://img.shields.io/badge/%E2%98%85-5%2C578-f3c969?labelColor=30363d) |
| **[Seep-Reverse-Lab](https://github.com/angusdevgo/Seep-Reverse-Lab)**<br><sub>工作站 / MCP / Skill</sub> | 统一管理 Android 和原生程序分析工具，记录调查与授权范围 | <sub>2026-12-07</sub><br>[v1.15.0](https://github.com/angusdevgo/Seep-Reverse-Lab/releases/tag/v1.15.0) | ![2,895 stars](https://img.shields.io/badge/%E2%98%85-2%2C895-f3c969?labelColor=30363d) |
| **[WinDbg MCP（第三方）](https://github.com/memoryforensics1/windbg-mcp)**<br><sub>WinDbg / MCP</sub> | 通过 MCP 接入 WinDbg 内核与用户态调试，覆盖 DbgEng 和 TTD | <sub>2026-10-07</sub> | ![48 stars](https://img.shields.io/badge/%E2%98%85-48-f3c969?labelColor=30363d) |
| **[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)**<br><sub>Ghidra 插件 / MCP</sub> | 把 Ghidra 的反编译结果和函数信息提供给 AI 客户端 | <sub>2026-10-10</sub><br>[2.0](https://github.com/LaurieWired/GhidraMCP/releases/tag/2.0) | ![12,351 stars](https://img.shields.io/badge/%E2%98%85-12%2C351-f3c969?labelColor=30363d) |
| **[VortexDBG](https://github.com/carlosadrianosj/VortexDBG)**<br><sub>Android 模拟器 / MCP</sub> | 脱离设备联合模拟 Android 原生库与 DEX/Java，查看 JNI 调用 | <sub>2026-07-16</sub> | ![14 stars](https://img.shields.io/badge/%E2%98%85-14-f3c969?labelColor=30363d) |
| **[droidsaw](https://github.com/droidsaw/droidsaw)**<br><sub>Android 反编译器 / MCP</sub> | 跨 DEX、Hermes 和 React Native 的 JS/Java 桥检查代码 | <sub>2026-06-11</sub> | ![42 stars](https://img.shields.io/badge/%E2%98%85-42-f3c969?labelColor=30363d) |
| **[Charles MCP Server](https://github.com/heizaheiza/Charles-mcp)**<br><sub>MCP</sub> | 通过 AI 客户端查询 Charles 实时流量和历史会话 | <sub>2026-06-23</sub><br>[v3.0.3](https://github.com/heizaheiza/Charles-mcp/releases/tag/v3.0.3) | ![337 stars](https://img.shields.io/badge/%E2%98%85-337-f3c969?labelColor=30363d) |
| **[Diaphora MCP](https://github.com/xTeardx/diaphora-mcp)**<br><sub>IDA / Diaphora / MCP</sub> | 比较 IDA 数据库，匹配函数并查看调用图变化 | <sub>2026-12-10</sub><br>[v3.0.1](https://github.com/xTeardx/diaphora-mcp/releases/tag/v3.0.1) | ![20 stars](https://img.shields.io/badge/%E2%98%85-20-f3c969?labelColor=30363d) |
| **[Reverify](https://github.com/2akouwu/reverify)**<br><sub>MCP / CLI / 验证层</sub> | 用字节、指令和行为证据复核 AI 的二进制分析结论 | <sub>2026-09-07</sub><br>[v0.11.0](https://github.com/2akouwu/reverify/releases/tag/v0.11.0) | ![1,371 stars](https://img.shields.io/badge/%E2%98%85-1%2C371-f3c969?labelColor=30363d) |
| **[usb-rea](https://github.com/emirmrkaljevic/usb-rea)**<br><sub>MCP / CLI</sub> | 从 USB 抓包推断设备协议，为仅有 Windows 厂商软件的设备生成驱动 | <sub>2026-12-19</sub><br>[v0.7.25](https://github.com/emirmrkaljevic/usb-rea/releases/tag/v0.7.25) | ![605 stars](https://img.shields.io/badge/%E2%98%85-605-f3c969?labelColor=30363d) |
| **[Binfera](https://github.com/Karib0u/binfera)**<br><sub>桌面工作站 / Web / CLI / MCP</sub> | 在本地分析 PE、ELF 或 Mach-O，查看 capa 规则命中和版本差异 | <sub>2026-12-17</sub><br>[v1.2.0](https://github.com/Karib0u/binfera/releases/tag/v1.2.0) | ![28 stars](https://img.shields.io/badge/%E2%98%85-28-f3c969?labelColor=30363d) |
| **[borer](https://github.com/borer-lol/borer)**<br><sub>桌面工作站 / CLI / MCP</sub> | 用 Rust 分析引擎反编译和模拟多架构函数（MCP 接口仍在迭代） | <sub>2026-12-19</sub><br>[v0.3.6](https://github.com/borer-lol/borer/releases/tag/v0.3.6) | ![57 stars](https://img.shields.io/badge/%E2%98%85-57-f3c969?labelColor=30363d) |
| **[ReverseAI](https://github.com/dagoSte/reverseai)**<br><sub>CLI / MCP</sub> | 在离线容器中检查原生程序、APK 或 JS 包，并将结论定位到文件字节 | <sub>2026-11-11</sub><br>[v0.9.0](https://github.com/dagoSte/reverseai/releases/tag/v0.9.0) | ![19 stars](https://img.shields.io/badge/%E2%98%85-19-f3c969?labelColor=30363d) |
| **[Marrow](https://github.com/utabk/marrow)**<br><sub>桌面工作站 / MCP 客户端</sub> | 在桌面查看 REA 的伪代码和函数图，并与 AI 共享会话（文档使用独立安装的 REA 6.8） | <sub>2026-11-04</sub><br>[v0.1.2](https://github.com/utabk/marrow/releases/tag/v0.1.2) | ![17 stars](https://img.shields.io/badge/%E2%98%85-17-f3c969?labelColor=30363d) |
| **[Traceglass](https://github.com/arhanali003/traceglass)**<br><sub>Skill</sub> | 追踪功能入口和输出，比较两版构建并标注源码位置（Beta） | <sub>2026-11-06</sub><br>[v0.2.0b1](https://github.com/arhanali003/traceglass/releases/tag/v0.2.0b1) | ![6 stars](https://img.shields.io/badge/%E2%98%85-6-f3c969?labelColor=30363d) |

## 相关资源与验证案例

| 资源 | 用途 |
| --- | --- |
| [awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | AI 逆向项目发现目录；评级基于 README 与安装检查，不代表源码安全或任务验证 |
| [awesome-reverse-engineering](https://github.com/morluto/awesome-reverse-engineering) | REA 作者整理的通用逆向工具与学习资源 |
| [Awesome REA (AIshihzong)](https://github.com/AIshihzong/awesome-reverse-engineer-anything) | AI 逆向与重建案例列表；逐条按出处标注是否真的用了 REA，附按被替代软件查找的索引和 REA 对照实验汇总；标签依据引用来源，未复现 |
| [REA workflows](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/references/evidence-workflows.md) | REA 随附的证据整理、版本比较与重建工作流参考 |
| [DX-Ball 重建案例](https://github.com/N0zoM1z0/dx-ball) | 固定编译器与原程序差分验证记录；仍依赖原始资源及部分 CRT 对象，并有待验证行为 |
| [Reversed with AI](https://reversedwithai.com/) | AI 逆向项目案例目录；每条记录目标、模型和工具并链接原始来源，结果以项目自述为准，未独立复现 |

## 工具评估维度

| 维度 | 检查重点 |
| --- | --- |
| 工具形态 | MCP、Skill、插件、Agent、桌面应用或知识库；Skill 提供方法，其他形态负责连接或操作工具 |
| 分析能力 | 静态分析、动态分析、流量分析、设备控制、浏览器自动化、代码重建和报告生成 |
| 写操作 | 是否支持重命名、注释、断点、Hook、设备操作或浏览器状态修改；执行前备份分析数据库和测试环境 |
| 上下文占用 | 是否支持按需加载、搜索、摘要、分片读取和最小化返回 |
| 任务产物 | 是否保存请求与响应样本、Hook 脚本、调用链、关键代码、环境依赖、复现代码、失败记录、证据和报告 |
| 部署方式 | 本地桌面、无头服务、Docker、虚拟机、越狱或 Root 设备、浏览器扩展、IDE 插件 |
| 维护情况 | 最近提交、Issue 响应、Release、安装文档、客户端与软件版本、实验性功能 |
| 版本边界 | 稳定版、预发布版和默认分支的能力差异；原厂接口与第三方实现的兼容性及独有能力 |
| 验证证据 | CI 的测试范围、真实样本与设备结果、跳过或失败项、独立复现、尝试次数和模型预算；区分工具运行成功与任务完成 |
| 依赖与成本 | 上游许可证、商业软件版本、硬件和设备要求、部署及更新成本、模型调用和遥测的数据范围 |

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
