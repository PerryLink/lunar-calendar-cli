"""显示模式管理"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
import pyfiglet
from typing import Dict, Any, List
from datetime import datetime
from dateutil.relativedelta import relativedelta


console = Console()


def _format_lunar_date(data: Dict[str, Any]) -> str:
    """格式化农历月日，包含闰月标记"""
    leap = '闰' if data.get('lunar_leap') else ''
    return f"{leap}{data['lunar_month_cn']}月{data['lunar_day_cn']}"


class DisplayManager:
    """显示管理器"""

    @staticmethod
    def show_simple(data: Dict[str, Any], fields: List[str]):
        """简洁模式显示"""
        lines = []
        lines.append(f"公历: {data['solar_date']}")

        if 'date' in fields:
            lunar_str = f"{data['ganzhi_year']}年 {_format_lunar_date(data)}"
            lines.append(f"[red]农历: {lunar_str}[/red]")

        if 'zodiac' in fields and data['zodiac']:
            lines.append(f"生肖: {data['zodiac']}")

        if 'festival' in fields and data['festival']:
            lines.append(f"节日: {data['festival']}")

        if 'solar-term' in fields and data['term']:
            lines.append(f"节气: {data['term']}")

        if 'ganzhi' in fields:
            lines.append(f"干支: {data['ganzhi_year']}")

        panel = Panel('\n'.join(lines), border_style="blue")
        console.print(panel)

    @staticmethod
    def show_fancy(data: Dict[str, Any], fields: List[str]):
        """艺术字模式显示"""
        # pyfiglet 仅支持 ASCII，中文农历无法生成艺术字，改用数字月日
        lunar_art = f"{data['lunar_month']:02d}-{data['lunar_day']:02d}"

        # 生成 ASCII 艺术字
        ascii_art = pyfiglet.figlet_format(lunar_art, font='banner3')

        # 红色显示
        console.print(f"[red]{ascii_art}[/red]")

        # 显示详细信息
        info_lines = []
        info_lines.append(f"公历: {data['solar_date']}")
        info_lines.append(f"农历: {data['ganzhi_year']}年 {_format_lunar_date(data)}")

        if 'zodiac' in fields and data['zodiac']:
            info_lines.append(f"生肖: {data['zodiac']}")

        if 'festival' in fields and data['festival']:
            info_lines.append(f"节日: {data['festival']}")

        if 'solar-term' in fields and data['term']:
            info_lines.append(f"节气: {data['term']}")

        console.print('\n'.join(info_lines))

    @staticmethod
    def show_minimal(data: Dict[str, Any], fields: List[str]):
        """最小化模式显示"""
        parts = [data['solar_date']]

        if 'date' in fields:
            parts.append(f"{data['ganzhi_year']}年 {_format_lunar_date(data)}")

        if 'zodiac' in fields and data['zodiac']:
            parts.append(data['zodiac'])

        if 'festival' in fields and data['festival']:
            parts.append(data['festival'])

        if 'solar-term' in fields and data['term']:
            parts.append(data['term'])

        print(' '.join(parts))

    @staticmethod
    def show_month(year: int, month: int, fields: List[str]):
        """显示整月农历对照"""
        from lunar_calendar_cli.core import LunarConverter

        table = Table(title=f"{year}年{month}月 农历对照表")
        table.add_column("公历", style="cyan")
        table.add_column("农历", style="red")
        table.add_column("生肖", style="yellow")
        table.add_column("节日/节气", style="green")

        start_date = datetime(year, month, 1)
        current_date = start_date

        while current_date.month == month:
            data = LunarConverter.convert(current_date)

            festival_term = []
            if data['festival']:
                festival_term.append(data['festival'])
            if data['term']:
                festival_term.append(data['term'])

            table.add_row(
                data['solar_date'],
                _format_lunar_date(data),
                data['zodiac'],
                '、'.join(festival_term)
            )

            current_date += relativedelta(days=1)

        console.print(table)
