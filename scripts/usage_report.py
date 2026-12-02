#!/usr/bin/env python3
"""자비스 로그의 '- 작업자:'·'- 계량:' 줄을 모아 작업자별 Claude 사용량(5시간 한도 %p)을 합산한다. 토큰을 쓰지 않는다."""
import argparse
import datetime as dt
import re
from collections import defaultdict
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--days', type=int, default=7)
ap.add_argument('--dir', default=str(Path.home() / 'Desktop' / '자비스' / 'logs'))
a = ap.parse_args()

since = dt.date.today() - dt.timedelta(days=a.days - 1)
stat = defaultdict(lambda: [0, 0, 0])  # 건수, 측정 건수, %p 합
for f in sorted(Path(a.dir).glob('*.md')):
    try:
        day = dt.date.fromisoformat(f.stem)
    except ValueError:
        continue
    if day < since:
        continue
    for entry in re.split(r'^## ', f.read_text(encoding='utf-8'), flags=re.M)[1:]:
        w = re.search(r'^- 작업자:\s*(.+)$', entry, re.M)
        if not w:
            continue
        who = re.split(r'[\s(|·]', w.group(1).strip())[0]
        s = stat[who]
        s[0] += 1
        m = re.search(r'^- 계량:.*?5h\s*(\d+)\s*(?:→|->)\s*(\d+)\s*%', entry, re.M)
        if m and int(m.group(2)) >= int(m.group(1)):  # 중간에 초기화된 기록은 뺀다
            s[1] += 1
            s[2] += int(m.group(2)) - int(m.group(1))

print(f'기간: {since} ~ {dt.date.today()}  (로그: {a.dir})')
if not stat:
    print('작업자·계량 기록이 아직 없습니다.')
    raise SystemExit
print(f'{"작업자":<16}{"건수":>5}{"측정":>5}{"Claude %p 합":>13}{"건당 평균":>10}')
for who, (n, k, total) in sorted(stat.items(), key=lambda x: -x[1][0]):
    avg = f'{total / k:.1f}' if k else '-'
    print(f'{who:<16}{n:>5}{k:>5}{total:>13}{avg:>10}')
print('※ 5시간 한도 %는 정수라 한 건만 보면 0~1로 보입니다. 여러 건의 평균을 보세요.')
