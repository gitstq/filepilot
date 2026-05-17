#!/usr/bin/env python3
"""
FilePilot - Lightweight Terminal File Manager
轻量级终端文件管理器

A blazing fast, Vim-inspired terminal file manager with zero dependencies.
纯Python实现，零依赖，跨平台支持。

Author: FilePilot Team
License: MIT
Version: 1.0.0
"""

import os
import sys
import shutil
import curses
import subprocess
import fnmatch
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Tuple, Dict, Callable

__version__ = "1.0.0"
__author__ = "FilePilot Team"


class FileEntry:
    """文件条目类，表示文件系统中的文件或目录"""

    def __init__(self, path: Path):
        self.path = path
        self.name = path.name
        self.is_dir = path.is_dir()
        self.stat = path.stat() if path.exists() else None

    @property
    def size(self) -> int:
        """获取文件大小"""
        if self.stat:
            return self.stat.st_size
        return 0

    @property
    def modified_time(self) -> datetime:
        """获取修改时间"""
        if self.stat:
            return datetime.fromtimestamp(self.stat.st_mtime)
        return datetime.now()

    @property
    def permissions(self) -> str:
        """获取权限字符串"""
        if self.stat:
            mode = self.stat.st_mode
            perms = ""
            perms += "d" if self.is_dir else "-"
            perms += "r" if mode & 0o400 else "-"
            perms += "w" if mode & 0o200 else "-"
            perms += "x" if mode & 0o100 else "-"
            perms += "r" if mode & 0o040 else "-"
            perms += "w" if mode & 0o020 else "-"
            perms += "x" if mode & 0o010 else "-"
            perms += "r" if mode & 0o004 else "-"
            perms += "w" if mode & 0o002 else "-"
            perms += "x" if mode & 0o001 else "-"
            return perms
        return "----------"

    def format_size(self) -> str:
        """格式化文件大小"""
        size = self.size
        if self.is_dir:
            return "<DIR>"
        for unit in ['B', 'K', 'M', 'G', 'T']:
            if size < 1024:
                return f"{size:.1f}{unit}" if unit != 'B' else f"{size}B"
            size /= 1024
        return f"{size:.1f}P"

    def __str__(self) -> str:
        return self.name


class FilePilot:
    """FilePilot主类 - 终端文件管理器"""

    # 颜色定义
    COLOR_DEFAULT = 1
    COLOR_DIR = 2
    COLOR_FILE = 3
    COLOR_EXEC = 4
    COLOR_HIDDEN = 5
    COLOR_SELECTED = 6
    COLOR_STATUS = 7
    COLOR_HEADER = 8
    COLOR_PREVIEW = 9
    COLOR_BORDER = 10

    def __init__(self, start_path: Optional[str] = None):
        self.current_path = Path(start_path or os.getcwd()).resolve()
        self.entries: List[FileEntry] = []
        self.selected_idx = 0
        self.scroll_offset = 0
        self.marked_files: set = set()
        self.show_hidden = False
        self.preview_mode = True
        self.search_query = ""
        self.search_mode = False
        self.message = ""
        self.message_time = 0
        self.clipboard: List[Path] = []
        self.clipboard_operation = None  # 'copy' or 'cut'
        self.sort_by = "name"  # name, size, time
        self.sort_reverse = False

    def init_colors(self):
        """初始化颜色方案"""
        curses.start_color()
        curses.use_default_colors()

        # 定义颜色对
        curses.init_pair(self.COLOR_DEFAULT, curses.COLOR_WHITE, -1)
        curses.init_pair(self.COLOR_DIR, curses.COLOR_CYAN, -1)
        curses.init_pair(self.COLOR_FILE, curses.COLOR_WHITE, -1)
        curses.init_pair(self.COLOR_EXEC, curses.COLOR_GREEN, -1)
        curses.init_pair(self.COLOR_HIDDEN, curses.COLOR_BLACK, -1)
        curses.init_pair(self.COLOR_SELECTED, curses.COLOR_BLACK, curses.COLOR_WHITE)
        curses.init_pair(self.COLOR_STATUS, curses.COLOR_BLACK, curses.COLOR_CYAN)
        curses.init_pair(self.COLOR_HEADER, curses.COLOR_YELLOW, -1)
        curses.init_pair(self.COLOR_PREVIEW, curses.COLOR_WHITE, -1)
        curses.init_pair(self.COLOR_BORDER, curses.COLOR_BLUE, -1)

    def refresh_entries(self):
        """刷新当前目录的文件列表"""
        try:
            self.entries = []

            # 添加上级目录
            if self.current_path.parent != self.current_path:
                parent = FileEntry(self.current_path.parent)
                parent.name = ".."
                self.entries.append(parent)

            # 获取目录内容
            for item in self.current_path.iterdir():
                if not self.show_hidden and item.name.startswith('.'):
                    continue
                self.entries.append(FileEntry(item))

            # 排序
            self.sort_entries()

            # 确保选中索引有效
            if self.selected_idx >= len(self.entries):
                self.selected_idx = max(0, len(self.entries) - 1)

        except PermissionError:
            self.show_message("Permission denied!")
        except Exception as e:
            self.show_message(f"Error: {str(e)}")

    def sort_entries(self):
        """排序文件列表"""
        def sort_key(entry: FileEntry):
            if entry.name == "..":
                return (0, "")
            if entry.is_dir:
                return (1, getattr(entry, self.sort_by))
            return (2, getattr(entry, self.sort_by))

        self.entries.sort(key=sort_key, reverse=self.sort_reverse)

    def get_entry_color(self, entry: FileEntry, is_selected: bool) -> int:
        """获取条目颜色"""
        if is_selected:
            return curses.color_pair(self.COLOR_SELECTED)

        if entry.name.startswith('.'):
            return curses.color_pair(self.COLOR_HIDDEN)

        if entry.is_dir:
            return curses.color_pair(self.COLOR_DIR)

        # 检查是否可执行
        if entry.stat and entry.stat.st_mode & 0o111:
            return curses.color_pair(self.COLOR_EXEC)

        return curses.color_pair(self.COLOR_FILE)

    def draw_border(self, stdscr, y1: int, x1: int, y2: int, x2: int):
        """绘制边框"""
        color = curses.color_pair(self.COLOR_BORDER)

        # 绘制角和边
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                if y == y1 or y == y2:
                    if x == x1:
                        stdscr.addch(y, x, '┌' if y == y1 else '└', color)
                    elif x == x2:
                        stdscr.addch(y, x, '┐' if y == y1 else '┘', color)
                    else:
                        stdscr.addch(y, x, '─', color)
                elif x == x1 or x == x2:
                    stdscr.addch(y, x, '│', color)

    def draw_header(self, stdscr, width: int):
        """绘制顶部标题栏"""
        header = f" FilePilot v{__version__} "
        path_str = str(self.current_path)
        if len(path_str) > width - len(header) - 4:
            path_str = "..." + path_str[-(width - len(header) - 7):]

        header_text = f"{header}│ {path_str}"
        stdscr.addstr(0, 0, header_text[:width-1].ljust(width-1),
                     curses.color_pair(self.COLOR_HEADER) | curses.A_BOLD)

    def draw_file_list(self, stdscr, height: int, width: int):
        """绘制文件列表"""
        list_height = height - 3  # 减去头部和状态栏
        list_width = width // 2 if self.preview_mode else width - 2

        # 调整滚动偏移
        if self.selected_idx < self.scroll_offset:
            self.scroll_offset = self.selected_idx
        elif self.selected_idx >= self.scroll_offset + list_height:
            self.scroll_offset = self.selected_idx - list_height + 1

        # 绘制文件列表
        for i in range(list_height):
            idx = self.scroll_offset + i
            y = i + 1

            if idx < len(self.entries):
                entry = self.entries[idx]
                is_selected = (idx == self.selected_idx)
                is_marked = entry.path in self.marked_files

                color = self.get_entry_color(entry, is_selected)

                # 构建显示文本
                prefix = "▸ " if is_selected else "  "
                mark = "✓ " if is_marked else "  "
                name = entry.name[:list_width-20]

                # 格式化大小和时间
                size_str = entry.format_size().rjust(8)
                time_str = entry.modified_time.strftime("%m-%d %H:%M")

                line = f"{prefix}{mark}{name:<{list_width-20}}{size_str} {time_str}"
                line = line[:list_width-1]

                stdscr.addstr(y, 1, line, color)

                # 清除该行剩余部分
                remaining = list_width - len(line) - 1
                if remaining > 0:
                    stdscr.addstr(y, len(line) + 1, " " * remaining, color)
            else:
                # 清空空行
                stdscr.addstr(y, 1, " " * (list_width - 2),
                             curses.color_pair(self.COLOR_DEFAULT))

        # 绘制分隔线
        if self.preview_mode:
            for y in range(1, height - 2):
                stdscr.addch(y, list_width, '│',
                           curses.color_pair(self.COLOR_BORDER))

    def draw_preview(self, stdscr, height: int, width: int):
        """绘制文件预览区域"""
        if not self.preview_mode or not self.entries:
            return

        preview_x = width // 2 + 1
        preview_width = width // 2 - 1
        preview_height = height - 3

        entry = self.entries[self.selected_idx] if self.selected_idx < len(self.entries) else None
        if not entry:
            return

        color = curses.color_pair(self.COLOR_PREVIEW)

        # 预览标题
        title = f" Preview: {entry.name[:preview_width-12]} "
        stdscr.addstr(1, preview_x, title, curses.color_pair(self.COLOR_HEADER))

        if entry.is_dir:
            # 目录预览 - 列出内容
            try:
                items = list(entry.path.iterdir())[:preview_height-4]
                for i, item in enumerate(items):
                    if i >= preview_height - 4:
                        break
                    name = item.name[:preview_width-4]
                    prefix = "📁 " if item.is_dir() else "📄 "
                    line = f"{prefix}{name}"
                    item_color = curses.color_pair(self.COLOR_DIR) if item.is_dir() else color
                    stdscr.addstr(3 + i, preview_x + 1, line[:preview_width-2], item_color)
            except PermissionError:
                stdscr.addstr(3, preview_x + 1, "Permission denied", color)
        else:
            # 文件预览
            try:
                # 尝试读取文本内容
                if entry.path.suffix.lower() in ['.txt', '.md', '.py', '.js', '.json', '.yaml', '.yml', '.csv', '.log', '.sh', '.bash', '.zsh']:
                    with open(entry.path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()[:preview_height-4]
                        for i, line in enumerate(lines):
                            if i >= preview_height - 4:
                                break
                            line = line.rstrip()[:preview_width-4]
                            stdscr.addstr(3 + i, preview_x + 1, line, color)
                elif entry.path.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']:
                    stdscr.addstr(3, preview_x + 1, "🖼️ Image file", color)
                    stdscr.addstr(4, preview_x + 1, f"Size: {entry.format_size()}", color)
                elif entry.path.suffix.lower() in ['.mp4', '.avi', '.mkv', '.mov', '.webm']:
                    stdscr.addstr(3, preview_x + 1, "🎬 Video file", color)
                    stdscr.addstr(4, preview_x + 1, f"Size: {entry.format_size()}", color)
                elif entry.path.suffix.lower() in ['.mp3', '.wav', '.flac', '.aac', '.ogg']:
                    stdscr.addstr(3, preview_x + 1, "🎵 Audio file", color)
                    stdscr.addstr(4, preview_x + 1, f"Size: {entry.format_size()}", color)
                elif entry.path.suffix.lower() in ['.zip', '.tar', '.gz', '.bz2', '.7z', '.rar']:
                    stdscr.addstr(3, preview_x + 1, "📦 Archive file", color)
                    stdscr.addstr(4, preview_x + 1, f"Size: {entry.format_size()}", color)
                else:
                    stdscr.addstr(3, preview_x + 1, f"📄 {entry.path.suffix or 'Binary'} file", color)
                    stdscr.addstr(4, preview_x + 1, f"Size: {entry.format_size()}", color)
            except Exception as e:
                stdscr.addstr(3, preview_x + 1, f"Cannot preview: {str(e)[:preview_width-4]}", color)

        # 绘制文件信息
        info_y = height - 4
        if info_y > 3:
            stdscr.addstr(info_y, preview_x + 1, "─" * (preview_width - 2), curses.color_pair(self.COLOR_BORDER))
            stdscr.addstr(info_y + 1, preview_x + 1, f"Permissions: {entry.permissions}", color)
            stdscr.addstr(info_y + 2, preview_x + 1, f"Modified: {entry.modified_time.strftime('%Y-%m-%d %H:%M:%S')}", color)

    def draw_status_bar(self, stdscr, height: int, width: int):
        """绘制底部状态栏"""
        if self.search_mode:
            status = f" Search: {self.search_query}_"
        elif self.message and datetime.now().timestamp() - self.message_time < 3:
            status = f" {self.message}"
        else:
            entry_count = len(self.entries)
            marked_count = len(self.marked_files)
            hidden_status = "H" if self.show_hidden else ""
            preview_status = "P" if self.preview_mode else ""
            sort_indicator = f"S:{self.sort_by[:1].upper()}{'↓' if self.sort_reverse else '↑'}"

            status_parts = [f" {entry_count} items"]
            if marked_count > 0:
                status_parts.append(f"{marked_count} marked")
            status_parts.append(f"{hidden_status}{preview_status}{sort_indicator}")

            status = " | ".join(status_parts)

        # 右侧显示快捷键提示
        shortcuts = " h/j/k/l:nav q:quit ?:help"
        available_width = width - 1
        status_len = len(status)
        shortcuts_len = len(shortcuts)

        if status_len + shortcuts_len > available_width:
            shortcuts = " ?:help"

        padding = " " * (available_width - status_len - len(shortcuts))
        full_status = f"{status}{padding}{shortcuts}"

        stdscr.addstr(height - 2, 0, full_status[:width-1],
                     curses.color_pair(self.COLOR_STATUS))

    def draw_help(self, stdscr, height: int, width: int):
        """绘制帮助界面"""
        help_text = [
            " FilePilot Help ",
            "",
            " Navigation:",
            "   j/↓      Move down",
            "   k/↑      Move up",
            "   h/←      Go to parent directory",
            "   l/→/Enter Open file/directory",
            "   gg       Go to top",
            "   G        Go to bottom",
            "",
            " File Operations:",
            "   Space    Mark/unmark file",
            "   a        Mark all",
            "   c        Copy marked files",
            "   x        Cut marked files",
            "   p        Paste files",
            "   d        Delete marked files",
            "   r        Rename file",
            "   n        Create new file",
            "   N        Create new directory",
            "",
            " View Options:",
            "   .        Toggle hidden files",
            "   P        Toggle preview mode",
            "   s        Change sort (name/size/time)",
            "   S        Toggle sort direction",
            "",
            " Search:",
            "   /        Start search",
            "   n        Next search result",
            "   N        Previous search result",
            "",
            " Other:",
            "   q        Quit",
            "   ?        Show this help",
            "   R        Refresh",
            "",
            " Press any key to close..."
        ]

        # 计算居中位置
        max_width = max(len(line) for line in help_text) + 4
        max_height = len(help_text) + 2
        start_y = max(0, (height - max_height) // 2)
        start_x = max(0, (width - max_width) // 2)

        # 绘制背景
        for y in range(start_y, min(start_y + max_height, height)):
            stdscr.addstr(y, start_x, " " * max_width,
                         curses.color_pair(self.COLOR_SELECTED))

        # 绘制帮助文本
        for i, line in enumerate(help_text):
            y = start_y + i + 1
            if y < height - 1:
                x = start_x + 2
                color = curses.color_pair(self.COLOR_HEADER) if i == 0 else curses.color_pair(self.COLOR_DEFAULT)
                stdscr.addstr(y, x, line[:max_width-4], color)

        stdscr.refresh()
        stdscr.getch()

    def show_message(self, msg: str):
        """显示临时消息"""
        self.message = msg
        self.message_time = datetime.now().timestamp()

    def navigate_up(self):
        """向上导航"""
        if self.selected_idx > 0:
            self.selected_idx -= 1

    def navigate_down(self):
        """向下导航"""
        if self.selected_idx < len(self.entries) - 1:
            self.selected_idx += 1

    def navigate_parent(self):
        """导航到父目录"""
        parent = self.current_path.parent
        if parent != self.current_path:
            # 记住当前目录名以便返回时定位
            current_name = self.current_path.name
            self.current_path = parent
            self.refresh_entries()
            # 尝试定位到之前的目录
            for i, entry in enumerate(self.entries):
                if entry.name == current_name:
                    self.selected_idx = i
                    break
            else:
                self.selected_idx = 0

    def navigate_into(self):
        """进入选中的目录或打开文件"""
        if not self.entries:
            return

        entry = self.entries[self.selected_idx]
        if entry.is_dir:
            self.current_path = entry.path.resolve()
            self.refresh_entries()
            self.selected_idx = 0
            self.scroll_offset = 0
        else:
            self.open_file(entry.path)

    def open_file(self, path: Path):
        """使用系统默认程序打开文件"""
        try:
            if sys.platform == 'darwin':  # macOS
                subprocess.run(['open', str(path)], check=True)
            elif sys.platform == 'win32':  # Windows
                os.startfile(str(path))
            else:  # Linux
                subprocess.run(['xdg-open', str(path)], check=True)
            self.show_message(f"Opened: {path.name}")
        except Exception as e:
            self.show_message(f"Cannot open: {str(e)}")

    def toggle_mark(self):
        """标记/取消标记文件"""
        if not self.entries:
            return

        entry = self.entries[self.selected_idx]
        if entry.path in self.marked_files:
            self.marked_files.remove(entry.path)
            self.show_message(f"Unmarked: {entry.name}")
        else:
            self.marked_files.add(entry.path)
            self.show_message(f"Marked: {entry.name}")

    def mark_all(self):
        """标记所有文件"""
        for entry in self.entries:
            if entry.name != "..":
                self.marked_files.add(entry.path)
        self.show_message("Marked all files")

    def delete_marked(self):
        """删除标记的文件"""
        if not self.marked_files:
            self.show_message("No files marked")
            return

        # 这里应该有一个确认对话框，简化处理
        deleted = 0
        for path in list(self.marked_files):
            try:
                if path.is_dir():
                    shutil.rmtree(path)
                else:
                    path.unlink()
                self.marked_files.discard(path)
                deleted += 1
            except Exception as e:
                self.show_message(f"Error deleting {path.name}: {str(e)}")
                return

        self.refresh_entries()
        self.show_message(f"Deleted {deleted} items")

    def copy_marked(self):
        """复制标记的文件到剪贴板"""
        if not self.marked_files:
            self.show_message("No files marked")
            return

        self.clipboard = list(self.marked_files)
        self.clipboard_operation = 'copy'
        self.show_message(f"Copied {len(self.clipboard)} items to clipboard")

    def cut_marked(self):
        """剪切标记的文件到剪贴板"""
        if not self.marked_files:
            self.show_message("No files marked")
            return

        self.clipboard = list(self.marked_files)
        self.clipboard_operation = 'cut'
        self.show_message(f"Cut {len(self.clipboard)} items to clipboard")

    def paste_clipboard(self):
        """粘贴剪贴板内容"""
        if not self.clipboard:
            self.show_message("Clipboard is empty")
            return

        pasted = 0
        for src_path in self.clipboard:
            try:
                dst_path = self.current_path / src_path.name
                if self.clipboard_operation == 'copy':
                    if src_path.is_dir():
                        shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
                    else:
                        shutil.copy2(src_path, dst_path)
                else:  # cut
                    shutil.move(str(src_path), str(dst_path))
                    self.marked_files.discard(src_path)
                pasted += 1
            except Exception as e:
                self.show_message(f"Error pasting {src_path.name}: {str(e)}")
                return

        if self.clipboard_operation == 'cut':
            self.clipboard = []
            self.clipboard_operation = None

        self.refresh_entries()
        self.show_message(f"Pasted {pasted} items")

    def rename_current(self, stdscr):
        """重命名当前文件"""
        if not self.entries:
            return

        entry = self.entries[self.selected_idx]
        if entry.name == "..":
            return

        # 简单的重命名提示
        curses.echo()
        stdscr.addstr(0, 0, f"Rename '{entry.name}' to: ",
                     curses.color_pair(self.COLOR_STATUS))
        stdscr.refresh()

        try:
            new_name = stdscr.getstr(0, len(f"Rename '{entry.name}' to: "), 256).decode('utf-8')
            if new_name and new_name != entry.name:
                new_path = entry.path.parent / new_name
                entry.path.rename(new_path)
                self.refresh_entries()
                self.show_message(f"Renamed to: {new_name}")
        except Exception as e:
            self.show_message(f"Error renaming: {str(e)}")
        finally:
            curses.noecho()

    def create_file(self, stdscr):
        """创建新文件"""
        curses.echo()
        stdscr.addstr(0, 0, "New file name: ",
                     curses.color_pair(self.COLOR_STATUS))
        stdscr.refresh()

        try:
            name = stdscr.getstr(0, 15, 256).decode('utf-8')
            if name:
                new_path = self.current_path / name
                new_path.touch()
                self.refresh_entries()
                self.show_message(f"Created: {name}")
        except Exception as e:
            self.show_message(f"Error creating file: {str(e)}")
        finally:
            curses.noecho()

    def create_directory(self, stdscr):
        """创建新目录"""
        curses.echo()
        stdscr.addstr(0, 0, "New directory name: ",
                     curses.color_pair(self.COLOR_STATUS))
        stdscr.refresh()

        try:
            name = stdscr.getstr(0, 20, 256).decode('utf-8')
            if name:
                new_path = self.current_path / name
                new_path.mkdir(parents=True)
                self.refresh_entries()
                self.show_message(f"Created directory: {name}")
        except Exception as e:
            self.show_message(f"Error creating directory: {str(e)}")
        finally:
            curses.noecho()

    def start_search(self, stdscr):
        """开始搜索"""
        self.search_mode = True
        self.search_query = ""
        curses.echo()

    def search_next(self):
        """搜索下一个匹配项"""
        if not self.search_query:
            return

        for i in range(self.selected_idx + 1, len(self.entries)):
            if self.search_query.lower() in self.entries[i].name.lower():
                self.selected_idx = i
                return

        # 从头开始搜索
        for i in range(0, self.selected_idx):
            if self.search_query.lower() in self.entries[i].name.lower():
                self.selected_idx = i
                return

    def search_prev(self):
        """搜索上一个匹配项"""
        if not self.search_query:
            return

        for i in range(self.selected_idx - 1, -1, -1):
            if self.search_query.lower() in self.entries[i].name.lower():
                self.selected_idx = i
                return

        # 从末尾开始搜索
        for i in range(len(self.entries) - 1, self.selected_idx, -1):
            if self.search_query.lower() in self.entries[i].name.lower():
                self.selected_idx = i
                return

    def handle_input(self, stdscr, key: int) -> bool:
        """处理用户输入，返回False表示退出"""
        if self.search_mode:
            if key == 27:  # ESC
                self.search_mode = False
                self.search_query = ""
                curses.noecho()
            elif key == 10:  # Enter
                self.search_mode = False
                curses.noecho()
                self.search_next()
            elif key == curses.KEY_BACKSPACE or key == 127:
                self.search_query = self.search_query[:-1]
            elif 32 <= key < 127:
                self.search_query += chr(key)
            return True

        # 普通模式
        if key == ord('q'):
            return False
        elif key == ord('j') or key == curses.KEY_DOWN:
            self.navigate_down()
        elif key == ord('k') or key == curses.KEY_UP:
            self.navigate_up()
        elif key == ord('h') or key == curses.KEY_LEFT:
            self.navigate_parent()
        elif key == ord('l') or key == curses.KEY_RIGHT or key == 10:
            self.navigate_into()
        elif key == ord('g'):
            # 等待第二个g
            next_key = stdscr.getch()
            if next_key == ord('g'):
                self.selected_idx = 0
                self.scroll_offset = 0
        elif key == ord('G'):
            self.selected_idx = len(self.entries) - 1
        elif key == ord(' '):
            self.toggle_mark()
            self.navigate_down()
        elif key == ord('a'):
            self.mark_all()
        elif key == ord('d'):
            self.delete_marked()
        elif key == ord('c'):
            self.copy_marked()
        elif key == ord('x'):
            self.cut_marked()
        elif key == ord('p'):
            self.paste_clipboard()
        elif key == ord('r'):
            self.rename_current(stdscr)
        elif key == ord('n'):
            self.create_file(stdscr)
        elif key == ord('N'):
            self.create_directory(stdscr)
        elif key == ord('.'):
            self.show_hidden = not self.show_hidden
            self.refresh_entries()
            self.show_message(f"Hidden files: {'ON' if self.show_hidden else 'OFF'}")
        elif key == ord('P'):
            self.preview_mode = not self.preview_mode
            self.show_message(f"Preview mode: {'ON' if self.preview_mode else 'OFF'}")
        elif key == ord('s'):
            # 切换排序方式
            sorts = ["name", "size", "time"]
            idx = sorts.index(self.sort_by)
            self.sort_by = sorts[(idx + 1) % len(sorts)]
            self.refresh_entries()
            self.show_message(f"Sort by: {self.sort_by}")
        elif key == ord('S'):
            self.sort_reverse = not self.sort_reverse
            self.refresh_entries()
            self.show_message(f"Sort: {'descending' if self.sort_reverse else 'ascending'}")
        elif key == ord('/'):
            self.start_search(stdscr)
        elif key == ord('n'):
            self.search_next()
        elif key == ord('N'):
            self.search_prev()
        elif key == ord('R'):
            self.refresh_entries()
            self.show_message("Refreshed")
        elif key == ord('?'):
            height, width = stdscr.getmaxyx()
            self.draw_help(stdscr, height, width)

        return True

    def draw(self, stdscr):
        """主绘制函数"""
        stdscr.clear()
        height, width = stdscr.getmaxyx()

        self.draw_header(stdscr, width)
        self.draw_file_list(stdscr, height, width)

        if self.preview_mode:
            self.draw_preview(stdscr, height, width)

        self.draw_status_bar(stdscr, height, width)

        stdscr.refresh()

    def run(self, stdscr):
        """主运行循环"""
        # 初始化
        curses.curs_set(0)  # 隐藏光标
        stdscr.timeout(100)  # 设置超时以便刷新消息
        self.init_colors()
        self.refresh_entries()

        running = True
        while running:
            self.draw(stdscr)

            key = stdscr.getch()
            if key != -1:
                running = self.handle_input(stdscr, key)


def main():
    """入口函数"""
    import argparse

    parser = argparse.ArgumentParser(
        description="FilePilot - Lightweight Terminal File Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  filepilot              # Open current directory
  filepilot /path/to/dir # Open specific directory
  filepilot --version    # Show version

Key bindings:
  h/j/k/l or arrows  Navigate
  Enter/l            Open file/directory
  Space              Mark file
  d                  Delete marked
  c/x/p              Copy/Cut/Paste
  r                  Rename
  n/N                New file/directory
  .                  Toggle hidden files
  P                  Toggle preview
  /                  Search
  ?                  Help
  q                  Quit
        """
    )

    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Directory to open (default: current directory)"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"FilePilot v{__version__}"
    )

    args = parser.parse_args()

    # 检查路径
    start_path = Path(args.path).resolve()
    if not start_path.exists():
        print(f"Error: Path does not exist: {start_path}", file=sys.stderr)
        sys.exit(1)

    if not start_path.is_dir():
        print(f"Error: Not a directory: {start_path}", file=sys.stderr)
        sys.exit(1)

    # 启动文件管理器
    app = FilePilot(str(start_path))

    try:
        curses.wrapper(app.run)
    except KeyboardInterrupt:
        print("\nFilePilot terminated.", file=sys.stderr)
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
