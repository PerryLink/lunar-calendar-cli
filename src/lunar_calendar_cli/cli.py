"""CLI 命令定义"""

import click
from datetime import datetime
from lunar_calendar_cli.core import LunarConverter
from lunar_calendar_cli.display import DisplayManager
from lunar_calendar_cli.utils import parse_date, parse_fields
from rich.console import Console
from rich.markup import escape

console = Console()


@click.command()
@click.argument('date', required=False)
@click.option('--date', '-d', 'date_opt', help='指定日期 (YYYY-MM-DD)')
@click.option('--month', '-m', help='显示整月农历对照 (YYYY-MM)')
@click.option('--style', '-s', type=click.Choice(['simple', 'fancy', 'minimal']),
              default='simple', help='显示模式')
@click.option('--show', default='date,zodiac,festival',
              help='显示内容: date,zodiac,festival,solar-term,ganzhi,all')
def main(date, date_opt, month, style, show):
    """农历日历 CLI 工具

    示例:

      lunar                    # 查询今天

      lunar 2024-02-10         # 转换指定日期

      lunar --month 2024-02    # 显示整月

      lunar --style fancy      # 艺术字模式
    """
    try:
        fields = parse_fields(show)

        # 处理整月显示
        if month:
            try:
                year, month_num = map(int, month.split('-'))
                DisplayManager.show_month(year, month_num, fields)
            except Exception as e:
                console.print(f"[red]错误: 无效的月份格式，请使用 YYYY-MM[/red]")
                raise click.Abort()
            return

        # 解析日期
        date_str = date_opt or date
        target_date = parse_date(date_str)

        # 转换农历
        lunar_data = LunarConverter.convert(target_date)

        # 显示结果
        if style == 'simple':
            DisplayManager.show_simple(lunar_data, fields)
        elif style == 'fancy':
            DisplayManager.show_fancy(lunar_data, fields)
        elif style == 'minimal':
            DisplayManager.show_minimal(lunar_data, fields)

    except ValueError as e:
        console.print(f"[red]错误: {escape(str(e))}[/red]")
        raise click.Abort()
    except Exception as e:
        console.print(f"[red]发生错误: {escape(str(e))}[/red]")
        raise click.Abort()


if __name__ == '__main__':
    main()
