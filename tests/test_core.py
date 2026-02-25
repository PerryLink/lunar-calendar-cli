"""核心功能测试"""

import pytest
from datetime import datetime
from lunar_calendar_cli.core import LunarConverter


def test_convert_spring_festival():
    """测试春节转换"""
    date = datetime(2024, 2, 10)
    result = LunarConverter.convert(date)

    assert result['lunar_month'] == 1
    assert result['lunar_day'] == 1
    assert result['festival'] == '春节'
    assert result['zodiac'] == '龙'


def test_convert_regular_date():
    """测试普通日期转换"""
    date = datetime(2024, 3, 15)
    result = LunarConverter.convert(date)

    assert result['solar_date'] == '2024-03-15'
    assert result['lunar_year'] == 2024
    assert 'ganzhi_year' in result
    assert 'zodiac' in result
