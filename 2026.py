import calendar

def get_holidays_2026():
    """2026년 대한민국 공휴일 (날짜와 이름) 정보를 반환합니다."""
    # 검색된 2026년 공휴일 정보 기반 (날짜: 공휴일 이름)
    # 대체 공휴일 포함, 근로자의 날(5/1)은 법정 공휴일은 아니지만 많은 기업이 쉬므로 참고용으로 포함
    holidays = {
        (1, 1): "신정",
        (2, 16): "설날 연휴",
        (2, 17): "설날",
        (2, 18): "설날 연휴",
        (3, 1): "삼일절",
        (3, 2): "삼일절 대체공휴일",
        (5, 1): "근로자의 날 (참고)",
        (5, 5): "어린이날",
        (5, 24): "부처님오신날",
        (5, 25): "부처님오신날 대체공휴일",
        (6, 3): "전국동시지방선거일",
        (6, 6): "현충일",
        (8, 15): "광복절",
        (8, 17): "광복절 대체공휴일",
        (9, 24): "추석 연휴",
        (9, 25): "추석",
        (9, 26): "추석 연휴",
        (10, 3): "개천절",
        (10, 5): "개천절 대체공휴일",
        (10, 9): "한글날",
        (12, 25): "크리스마스 (성탄절)"
    }
    return holidays

def print_holiday_calendar(year):
    """지정된 연도의 공휴일을 표시하는 캘린더를 출력합니다."""
    
    # 2026년 공휴일 정보 가져오기
    holidays = get_holidays_2026()
    
    # 캘린더 객체 생성
    cal = calendar.Calendar()
    
    print(f"**🌟 2026년 대한민국 공휴일 캘린더 🌟**\n")
    
    # 1월부터 12월까지 반복
    for month in range(1, 13):
        print(f"---")
        print(f"### {month}월\n")
        
        # 월별 달력 데이터를 주 단위로 가져오기 (0:월, 1:화, ..., 6:일)
        month_data = cal.monthdayscalendar(year, month)
        
        # 헤더 출력 (월요일 시작 기준)
        header = "| 월 | 화 | 수 | 목 | 금 | 토 | 일 |"
        separator = "|---:|---:|---:|---:|---:|---:|---:|"
        print(header)
        print(separator)
        
        # 공휴일 리스트 저장용
        month_holiday_list = []
        
        for week in month_data:
            week_str = "| "
            for day_of_week, day in enumerate(week):
                if day == 0:
                    # 해당 월에 속하지 않는 날짜
                    week_str += " |"
                else:
                    is_holiday = False
                    # 공휴일 확인
                    if (month, day) in holidays:
                        # **굵게** 표시
                        week_str += f"**{day}** |"
                        is_holiday = True
                    # 일요일 확인 (주말은 빨간색으로 간주)
                    elif day_of_week == calendar.SUNDAY:
                        week_str += f"*{day}* |" # *기울임* 표시
                    else:
                        week_str += f"{day} |"
                        
                    # 공휴일 정보 리스트에 추가 (중복 방지)
                    if is_holiday:
                        holiday_name = holidays[(month, day)]
                        # 날짜와 이름이 같은 공휴일은 중복 추가 방지
                        if (day, holiday_name) not in month_holiday_list:
                             month_holiday_list.append((day, holiday_name))
            
            print(week_str)

        # 해당 월의 공휴일 목록 출력
        if month_holiday_list:
            print("\n> **공휴일 목록:**")
            for day, name in month_holiday_list:
                print(f"> * **{day}일:** {name}")
        else:
            print("\n> **공휴일 목록:** 없음")
            
    print("\n---")
    print("**참고:**\n- **굵게** 표시된 날짜는 공휴일(대체공휴일 포함)입니다.\n- *기울임* 표시된 날짜는 일반적인 일요일입니다.")


# 2026년 캘린더 생성 및 출력
print_holiday_calendar(2026)
