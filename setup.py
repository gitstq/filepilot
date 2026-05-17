#!/usr/bin/env python3
"""
FilePilot - Setup script
"""

from setuptools import setup, find_packages
from pathlib import Path

# 读取README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="filepilot",
    version="1.0.0",
    author="FilePilot Team",
    author_email="filepilot@example.com",
    description="🚀 FilePilot - Lightweight Terminal File Manager | 轻量级终端文件管理器",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/filepilot",
    py_modules=["filepilot"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console :: Curses",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: System :: Filesystems",
        "Topic :: System :: Shells",
        "Topic :: Utilities",
        "Typing :: Typed",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "filepilot=filepilot:main",
            "fp=filepilot:main",
        ],
    },
    keywords="file-manager terminal tui cli file-explorer vim-like",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/filepilot/issues",
        "Source": "https://github.com/gitstq/filepilot",
        "Documentation": "https://github.com/gitstq/filepilot#readme",
    },
)
