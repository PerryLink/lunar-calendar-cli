"""工具函数"""

from datetime import datetime
from dateutil import parser
from typing import Optional


def parse_date(date_str: Optional[str]) -> datetime:
    """解析日期字符串"""
    if not date_str:
        return datetime.now()

    try:
        return parser.parse(date_str)
    except Exception:
        raise ValueError(f"无效的日期格式: {date_str}，请使用 YYYY-MM-DD 格式")


def parse_fields(fields_str: str) -> list:
    """解析显示字段"""
    if fields_str == 'all':
        return ['date', 'zodiac', 'festival', 'solar-term', 'ganzhi']

    return [f.strip() for f in fields_str.split(',')]
