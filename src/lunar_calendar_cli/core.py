"""核心转换逻辑"""

from datetime import datetime
from borax.calendars.lunardate import LunarDate
from typing import Dict, Any


class LunarConverter:
    """农历转换器"""

    @staticmethod
    def convert(date: datetime) -> Dict[str, Any]:
        """转换公历日期为农历信息"""
        lunar = LunarDate.from_solar_date(date.year, date.month, date.day)

        result = {
            'solar_date': date.strftime('%Y-%m-%d'),
            'lunar_year': lunar.year,
            'lunar_month': lunar.month,
            'lunar_day': lunar.day,
            'lunar_leap': lunar.leap,
            'lunar_year_cn': lunar.cn_year,
            'lunar_month_cn': lunar.cn_month,
            'lunar_day_cn': lunar.cn_day,
            'ganzhi_year': lunar.gz_year,
            'zodiac': lunar.animal,
            'term': lunar.term or '',
            'festival': '',
        }

        # 获取节日信息
        festivals = []
        if lunar.month == 1 and lunar.day == 1:
            festivals.append('春节')
        elif lunar.month == 1 and lunar.day == 15:
            festivals.append('元宵节')
        elif lunar.month == 5 and lunar.day == 5:
            festivals.append('端午节')
        elif lunar.month == 7 and lunar.day == 7:
            festivals.append('七夕节')
        elif lunar.month == 8 and lunar.day == 15:
            festivals.append('中秋节')
        elif lunar.month == 9 and lunar.day == 9:
            festivals.append('重阳节')
        elif lunar.month == 12 and lunar.day == 8:
            festivals.append('腊八节')

        result['festival'] = '、'.join(festivals)

        return result
