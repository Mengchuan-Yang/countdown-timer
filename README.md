# 倒计时器 (Countdown Timer)

一个简洁实用的 Windows 桌面倒计时程序，基于 Python tkinter 构建。

## 功能

-   手动输入时/分/秒，精确到 0.1 秒
-   快捷预设：1 分钟、3 分钟、5 分钟、10 分钟、15 分钟、30 分钟
-   开始 / 暂停 / 继续 / 重置
-   进度条直观显示剩余时间
-   倒计时结束：屏幕闪烁 + 系统提示音
-   暗色主题界面
-   单文件 exe，无需安装 Python

## 截图

```
┌──────────────────────────────┐
│        倒 计 时 器            │
│                              │
│       00:03:27               │
│   ████████████░░░░░░░░░░     │
│                              │
│   时[0]  分[3]  秒[0]        │
│                              │
│ [1分][3分][5分][10分][15分]  │
│                              │
│    [开始] [暂停] [重置]       │
└──────────────────────────────┘
```

## 快速开始

### 方式一：下载 exe（推荐）

从 [Releases](../../releases) 页面下载最新版 `倒计时器.exe`，双击即可运行。

### 方式二：从源码运行

```bash
# 克隆仓库
git clone https://github.com/<your-username>/countdown-timer.git
cd countdown-timer

# 运行
python countdown.py
```

依赖：Python 3.10+，仅使用标准库（tkinter），无需额外安装。

### 方式三：自行打包

```bash
# 安装 PyInstaller
pip install pyinstaller

# 一键打包（Windows）
build.bat

# 或手动打包
pyinstaller --onefile --windowed --name "倒计时器" countdown.py

# 输出文件在 dist/ 目录下
```

## 版本历史

| 版本 | 日期 | 说明 |
|---|---|---|
| v1.0.0 | 2026-05-21 | 首个正式版本 |

## 技术栈

-   Python 3.12
-   tkinter（标准库 GUI）
-   PyInstaller（打包）

## 许可证

[MIT](LICENSE)
