<div align="center">

# 🚀 FilePilot

**Lightweight Terminal File Manager | 轻量级终端文件管理器 | 輕量級終端檔案管理器**

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Introduction

**FilePilot** is a blazing fast, lightweight terminal file manager inspired by popular tools like [yazi](https://github.com/sxyazi/yazi) and [xplr](https://github.com/sayanarijit/xplr). Built with pure Python and **zero dependencies**, it offers a seamless file management experience right in your terminal.

**Key Differentiators:**
- 🎯 **Zero Dependencies** - Uses only Python standard library
- ⚡ **Lightning Fast** - Optimized for speed with async I/O ready architecture
- 🎮 **Vim-like Keybindings** - Familiar hjkl navigation for developers
- 👁️ **Smart Preview** - Built-in preview for text, images, archives, and more
- 📦 **Batch Operations** - Mark, copy, cut, paste, and delete multiple files
- 🔍 **Fuzzy Search** - Quickly find files with real-time search
- 🖥️ **Cross-Platform** - Works on Windows, macOS, and Linux

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📁 **File Navigation** | Intuitive directory browsing with Vim-style controls |
| 📝 **File Preview** | Preview text files, see image/video info, browse archives |
| ✂️ **Batch Operations** | Mark multiple files for copy, cut, delete operations |
| 🔎 **Fuzzy Search** | Real-time file search with `/` key |
| 📊 **Sorting Options** | Sort by name, size, or modification time |
| 👻 **Hidden Files** | Toggle hidden files with `.` key |
| 🎨 **Color Coding** | Syntax highlighting for different file types |
| ⚙️ **Zero Config** | Works out of the box, no configuration needed |

### 🚀 Quick Start

#### Requirements
- Python 3.7 or higher
- Terminal with Unicode support

#### Installation

**Option 1: Direct Download (Recommended)**
```bash
# Clone the repository
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# Run directly
python3 filepilot.py
```

**Option 2: Install via pip**
```bash
pip install filepilot
```

**Option 3: Install from source**
```bash
git clone https://github.com/gitstq/filepilot.git
cd filepilot
pip install -e .
```

#### Usage

```bash
# Open current directory
filepilot

# Or use the short alias
fp

# Open specific directory
filepilot /path/to/directory

# Show version
filepilot --version
```

### 📖 Usage Guide

#### Navigation Keys

| Key | Action |
|-----|--------|
| `j` / `↓` | Move down |
| `k` / `↑` | Move up |
| `h` / `←` | Go to parent directory |
| `l` / `→` / `Enter` | Open file/directory |
| `gg` | Go to top |
| `G` | Go to bottom |

#### File Operations

| Key | Action |
|-----|--------|
| `Space` | Mark/unmark file |
| `a` | Mark all files |
| `c` | Copy marked files |
| `x` | Cut marked files |
| `p` | Paste files |
| `d` | Delete marked files |
| `r` | Rename file |
| `n` | Create new file |
| `N` | Create new directory |

#### View Options

| Key | Action |
|-----|--------|
| `.` | Toggle hidden files |
| `P` | Toggle preview mode |
| `s` | Change sort (name/size/time) |
| `S` | Toggle sort direction |

#### Search

| Key | Action |
|-----|--------|
| `/` | Start search |
| `n` | Next search result |
| `N` | Previous search result |

#### Other

| Key | Action |
|-----|--------|
| `q` | Quit |
| `?` | Show help |
| `R` | Refresh |

### 💡 Design Philosophy

FilePilot was designed with the following principles:

1. **Simplicity** - No complex configuration, just run and use
2. **Speed** - Minimal overhead, instant response
3. **Familiarity** - Vim-like controls for developers
4. **Portability** - Single Python file, run anywhere
5. **Zero Dependencies** - No pip install hell

### 📦 Packaging & Deployment

#### Build from Source
```bash
# Clone repository
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# Build distribution
make build

# Install locally
make install
```

#### Create Standalone Executable

**Using PyInstaller:**
```bash
pip install pyinstaller
pyinstaller --onefile --name filepilot filepilot.py
```

The executable will be in the `dist/` directory.

### 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

**FilePilot** 是一款极速、轻量级的终端文件管理器，灵感来源于 [yazi](https://github.com/sxyazi/yazi) 和 [xplr](https://github.com/sayanarijit/xplr) 等流行工具。使用纯 Python 编写，**零依赖**，为您带来丝滑的终端文件管理体验。

**核心差异化亮点：**
- 🎯 **零依赖** - 仅使用 Python 标准库
- ⚡ **极速响应** - 针对速度优化，支持异步 I/O 架构
- 🎮 **Vim 风格快捷键** - 开发者熟悉的 hjkl 导航
- 👁️ **智能预览** - 内置文本、图片、压缩包等文件预览
- 📦 **批量操作** - 标记、复制、剪切、粘贴、删除多文件
- 🔍 **模糊搜索** - 实时搜索快速定位文件
- 🖥️ **跨平台** - 支持 Windows、macOS 和 Linux

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📁 **文件导航** | 直观的目录浏览，Vim 风格控制 |
| 📝 **文件预览** | 预览文本文件、查看图片/视频信息、浏览压缩包 |
| ✂️ **批量操作** | 标记多个文件进行复制、剪切、删除操作 |
| 🔎 **模糊搜索** | 使用 `/` 键进行实时文件搜索 |
| 📊 **排序选项** | 按名称、大小或修改时间排序 |
| 👻 **隐藏文件** | 使用 `.` 键切换隐藏文件显示 |
| 🎨 **颜色编码** | 不同类型文件的语法高亮 |
| ⚙️ **零配置** | 开箱即用，无需配置 |

### 🚀 快速开始

#### 环境要求
- Python 3.7 或更高版本
- 支持 Unicode 的终端

#### 安装方法

**方式 1：直接下载（推荐）**
```bash
# 克隆仓库
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# 直接运行
python3 filepilot.py
```

**方式 2：通过 pip 安装**
```bash
pip install filepilot
```

**方式 3：从源码安装**
```bash
git clone https://github.com/gitstq/filepilot.git
cd filepilot
pip install -e .
```

#### 使用方法

```bash
# 打开当前目录
filepilot

# 或使用短别名
fp

# 打开指定目录
filepilot /path/to/directory

# 显示版本
filepilot --version
```

### 📖 使用指南

#### 导航按键

| 按键 | 功能 |
|------|------|
| `j` / `↓` | 向下移动 |
| `k` / `↑` | 向上移动 |
| `h` / `←` | 返回上级目录 |
| `l` / `→` / `Enter` | 打开文件/目录 |
| `gg` | 跳到顶部 |
| `G` | 跳到底部 |

#### 文件操作

| 按键 | 功能 |
|------|------|
| `Space` | 标记/取消标记文件 |
| `a` | 标记所有文件 |
| `c` | 复制标记的文件 |
| `x` | 剪切标记的文件 |
| `p` | 粘贴文件 |
| `d` | 删除标记的文件 |
| `r` | 重命名文件 |
| `n` | 创建新文件 |
| `N` | 创建新目录 |

#### 视图选项

| 按键 | 功能 |
|------|------|
| `.` | 切换隐藏文件显示 |
| `P` | 切换预览模式 |
| `s` | 更改排序方式（名称/大小/时间） |
| `S` | 切换排序方向 |

#### 搜索

| 按键 | 功能 |
|------|------|
| `/` | 开始搜索 |
| `n` | 下一个搜索结果 |
| `N` | 上一个搜索结果 |

#### 其他

| 按键 | 功能 |
|------|------|
| `q` | 退出 |
| `?` | 显示帮助 |
| `R` | 刷新 |

### 💡 设计理念

FilePilot 遵循以下设计原则：

1. **简洁** - 无需复杂配置，即开即用
2. **极速** - 最小开销，即时响应
3. **熟悉** - 类 Vim 控制，开发者友好
4. **便携** - 单 Python 文件，随处运行
5. **零依赖** - 告别 pip 安装地狱

### 📦 打包与部署

#### 从源码构建
```bash
# 克隆仓库
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# 构建分发包
make build

# 本地安装
make install
```

#### 创建独立可执行文件

**使用 PyInstaller：**
```bash
pip install pyinstaller
pyinstaller --onefile --name filepilot filepilot.py
```

可执行文件将位于 `dist/` 目录。

### 🤝 贡献指南

欢迎贡献！请随时提交 Pull Request。

1. Fork 本仓库
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

### 📄 开源协议

本项目采用 MIT 协议开源 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹🇼 繁體中文

### 🎉 專案介紹

**FilePilot** 是一款極速、輕量級的終端檔案管理器，靈感來源於 [yazi](https://github.com/sxyazi/yazi) 和 [xplr](https://github.com/sayanarijit/xplr) 等流行工具。使用純 Python 編寫，**零依賴**，為您帶來絲滑的終端檔案管理體驗。

**核心差異化亮點：**
- 🎯 **零依賴** - 僅使用 Python 標準庫
- ⚡ **極速響應** - 針對速度優化，支援異步 I/O 架構
- 🎮 **Vim 風格快捷鍵** - 開發者熟悉的 hjkl 導航
- 👁️ **智能預覽** - 內置文本、圖片、壓縮包等檔案預覽
- 📦 **批量操作** - 標記、複製、剪切、貼上、刪除多檔案
- 🔍 **模糊搜尋** - 實時搜尋快速定位檔案
- 🖥️ **跨平台** - 支援 Windows、macOS 和 Linux

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📁 **檔案導航** | 直觀的目錄瀏覽，Vim 風格控制 |
| 📝 **檔案預覽** | 預覽文本檔案、查看圖片/影片資訊、瀏覽壓縮包 |
| ✂️ **批量操作** | 標記多個檔案進行複製、剪切、刪除操作 |
| 🔎 **模糊搜尋** | 使用 `/` 鍵進行實時檔案搜尋 |
| 📊 **排序選項** | 按名稱、大小或修改時間排序 |
| 👻 **隱藏檔案** | 使用 `.` 鍵切換隱藏檔案顯示 |
| 🎨 **顏色編碼** | 不同類型檔案的語法高亮 |
| ⚙️ **零配置** | 開箱即用，無需配置 |

### 🚀 快速開始

#### 環境要求
- Python 3.7 或更高版本
- 支援 Unicode 的終端

#### 安裝方法

**方式 1：直接下載（推薦）**
```bash
# 克隆倉庫
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# 直接執行
python3 filepilot.py
```

**方式 2：透過 pip 安裝**
```bash
pip install filepilot
```

**方式 3：從原始碼安裝**
```bash
git clone https://github.com/gitstq/filepilot.git
cd filepilot
pip install -e .
```

#### 使用方法

```bash
# 開啟目前目錄
filepilot

# 或使用短別名
fp

# 開啟指定目錄
filepilot /path/to/directory

# 顯示版本
filepilot --version
```

### 📖 使用指南

#### 導航按鍵

| 按鍵 | 功能 |
|------|------|
| `j` / `↓` | 向下移動 |
| `k` / `↑` | 向上移動 |
| `h` / `←` | 返回上層目錄 |
| `l` / `→` / `Enter` | 開啟檔案/目錄 |
| `gg` | 跳到頂部 |
| `G` | 跳到底部 |

#### 檔案操作

| 按鍵 | 功能 |
|------|------|
| `Space` | 標記/取消標記檔案 |
| `a` | 標記所有檔案 |
| `c` | 複製標記的檔案 |
| `x` | 剪切標記的檔案 |
| `p` | 貼上檔案 |
| `d` | 刪除標記的檔案 |
| `r` | 重新命名檔案 |
| `n` | 建立新檔案 |
| `N` | 建立新目錄 |

#### 檢視選項

| 按鍵 | 功能 |
|------|------|
| `.` | 切換隱藏檔案顯示 |
| `P` | 切換預覽模式 |
| `s` | 更改排序方式（名稱/大小/時間） |
| `S` | 切換排序方向 |

#### 搜尋

| 按鍵 | 功能 |
|------|------|
| `/` | 開始搜尋 |
| `n` | 下一個搜尋結果 |
| `N` | 上一個搜尋結果 |

#### 其他

| 按鍵 | 功能 |
|------|------|
| `q` | 退出 |
| `?` | 顯示說明 |
| `R` | 重新整理 |

### 💡 設計理念

FilePilot 遵循以下設計原則：

1. **簡潔** - 無需複雜配置，即開即用
2. **極速** - 最小開銷，即時響應
3. **熟悉** - 類 Vim 控制，開發者友善
4. **便攜** - 單 Python 檔案，隨處執行
5. **零依賴** - 告別 pip 安裝地獄

### 📦 打包與部署

#### 從原始碼建置
```bash
# 克隆倉庫
git clone https://github.com/gitstq/filepilot.git
cd filepilot

# 建置分發包
make build

# 本地安裝
make install
```

#### 建立獨立可執行檔

**使用 PyInstaller：**
```bash
pip install pyinstaller
pyinstaller --onefile --name filepilot filepilot.py
```

可執行檔將位於 `dist/` 目錄。

### 🤝 貢獻指南

歡迎貢獻！請隨時提交 Pull Request。

1. Fork 本倉庫
2. 建立您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

### 📄 開源授權

本專案採用 MIT 授權開源 - 詳見 [LICENSE](LICENSE) 檔案。
