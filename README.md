# lunar-calendar-cli

> An elegant CLI tool for querying Chinese lunar calendar dates

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/lunar-calendar-cli)](https://pypi.org/project/lunar-calendar-cli/)

---

## Features

- Query today's lunar date instantly
- Convert any Gregorian date to the lunar calendar
- Display a full month's Gregorian-to-lunar reference table
- Multiple display styles: Simple / Fancy (ASCII art) / Minimal
- Customizable output fields
- Supports Chinese zodiac, solar terms, and traditional festivals

## Quick Start

### Install with pipx (recommended)

```bash
pipx install lunar-calendar-cli
```

### Install with pip

```bash
pip install lunar-calendar-cli
```

### Install from source

```bash
git clone https://github.com/PerryLink/lunar-calendar-cli.git
cd lunar-calendar-cli
poetry install
```

## Usage

```bash
# Query today's lunar date
lunar

# Convert a specific date
lunar 2024-02-10
lunar --date 2024-02-10

# Show a full month
lunar --month 2024-02

# Display styles
lunar --style simple    # default: clean grouped layout
lunar --style fancy     # ASCII art with red highlights
lunar --style minimal   # plain text, pipe-friendly

# Customize output fields
lunar --show date,zodiac
lunar --show date,zodiac,festival,solar-term
lunar --show all
```

**Available fields:** `date`, `zodiac`, `festival`, `solar-term`, `ganzhi`, `all`

## Project Structure

```
lunar-calendar-cli/
├── src/
│   └── lunar_calendar_cli/
│       ├── cli.py        # CLI entry point (click)
│       ├── core.py       # Lunar conversion logic
│       ├── display.py    # Rendering and styles
│       ├── utils.py      # Date parsing helpers
│       ├── __init__.py
│       └── __main__.py
├── tests/
├── pyproject.toml
└── README.md
```

## Tech Stack

| Library | Purpose |
|---|---|
| [click](https://click.palletsprojects.com/) | CLI framework |
| [borax](https://github.com/kinegratii/borax) | Lunar conversion, solar terms, festivals, zodiac |
| [rich](https://github.com/Textualize/rich) | Colored terminal output and tables |
| [pyfiglet](https://github.com/pwaller/pyfiglet) | ASCII art large-font rendering |
| [python-dateutil](https://github.com/dateutil/dateutil) | Date parsing utilities |

## License

Copyright 2026 PerryLink (novelnexusai@outlook.com)

Licensed under the [Apache License 2.0](LICENSE).

---

---

# lunar-calendar-cli

> 一个优雅的农历日期查询 CLI 工具

[![Python 版本](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![许可证](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/lunar-calendar-cli)](https://pypi.org/project/lunar-calendar-cli/)

---

## 核心特性

- 快速查询今天的农历日期
- 将任意公历日期转换为农历
- 显示整月公历与农历对照表
- 多种显示风格：简洁 / 艺术字 / 最小化
- 可自定义输出字段
- 支持中国生肖、节气和传统节日

## 快速开始

### 使用 pipx 安装（推荐）

```bash
pipx install lunar-calendar-cli
```

### 使用 pip 安装

```bash
pip install lunar-calendar-cli
```

### 从源码安装

```bash
git clone https://github.com/PerryLink/lunar-calendar-cli.git
cd lunar-calendar-cli
poetry install
```

## 使用指南

```bash
# 查询今天的农历日期
lunar

# 转换指定日期
lunar 2024-02-10
lunar --date 2024-02-10

# 显示整月对照
lunar --month 2024-02

# 显示风格
lunar --style simple    # 默认：清晰分组布局
lunar --style fancy     # ASCII 艺术字，红色高亮
lunar --style minimal   # 纯文本，适合脚本和管道

# 自定义输出字段
lunar --show date,zodiac
lunar --show date,zodiac,festival,solar-term
lunar --show all
```

**可用字段：** `date`（农历日期）、`zodiac`（生肖）、`festival`（传统节日）、`solar-term`（节气）、`ganzhi`（干支纪年）、`all`（所有信息）

## 项目结构

```
lunar-calendar-cli/
├── src/
│   └── lunar_calendar_cli/
│       ├── cli.py        # CLI 入口（click）
│       ├── core.py       # 农历转换逻辑
│       ├── display.py    # 渲染与样式
│       ├── utils.py      # 日期解析辅助
│       ├── __init__.py
│       └── __main__.py
├── tests/
├── pyproject.toml
└── README.md
```

## 技术栈

| 库 | 用途 |
|---|---|
| [click](https://click.palletsprojects.com/) | CLI 框架 |
| [borax](https://github.com/kinegratii/borax) | 农历转换、节气、节日、生肖 |
| [rich](https://github.com/Textualize/rich) | 彩色终端输出与表格 |
| [pyfiglet](https://github.com/pwaller/pyfiglet) | ASCII 艺术字大字体渲染 |
| [python-dateutil](https://github.com/dateutil/dateutil) | 日期解析工具 |

## 许可证

Copyright 2026 PerryLink (novelnexusai@outlook.com)

本项目基于 [Apache License 2.0](LICENSE) 开源。
