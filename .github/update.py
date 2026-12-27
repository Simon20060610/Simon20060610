from pathlib import Path
import os, re, urllib.request, xml.etree.ElementTree as ET
from datetime import date
from html.parser import HTMLParser

# Only literal, reviewed copy can reach the README. Never print feed metadata.
notes = {
    '2026/07/21/ROBOCON-2026-Navigation/': ('机器人如何找到场上的箱子？', '先在场地图上确定机器人的位置，再从点云里定位箱子。把两者换算到同一坐标系，才能得到机器人需要移动的方向和距离。'),
    '2026/06/19/Toy2-Raspberry-Pi-Desktop-Companion/': ('怎样排查桌宠没有出声的问题？', '先单独验证摄像头的在座判断，再检查提醒条件是否满足。最后用固定短句测试语音合成和播放，就能把感知、决策和音频故障分开。'),
    '2025/11/23/RT-Thread_NXP_MCXA346/': ('一盏呼吸灯需要怎样的 PWM 波形？', '保持周期不变，让占空比逐步增加再减小。每个周期里 LED 点亮的时间随之变化，亮度就会平滑起伏。')
}

def fetch(url):
    with urllib.request.urlopen(url, timeout=25) as r:
        return r.read(4000000)

def sync(data, base):
    links = {i.findtext('link') for i in ET.fromstring(data).findall('./channel/item')}
    lines = [f'<details>\n<summary>{title}</summary>\n\n{body}\n\n</details>'
             for path,(title,body) in sorted(notes.items(),reverse=True) if base+path in links]
    if not lines: return
    p=Path('README.md')
    head,tail=p.read_text().split('<!-- notes:start -->')
    tail=tail.split('<!-- notes:end -->')[1]
    p.write_text(head+'<!-- notes:start -->\n\n'+'\n\n'.join(lines[:3])+'\n\n<!-- notes:end -->'+tail)

class Grid(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('data-level') in ('0','1','2','3','4') and 'data-date' in a:
            self.cells[date.fromisoformat(a['data-date'])]=int(a['data-level'])

def draw(data):
    g=Grid()
    g.feed(data.decode())
    days=sorted(g.cells)[-364:]
    if len(days)!=364 or (days[-1]-days[0]).days!=363: raise ValueError('Incomplete calendar')
    levels=[g.cells[d] for d in days]
    active=sum(bool(x) for x in levels)
    weeks=sum(any(levels[i:i+7]) for i in range(0,364,7))
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 202" width="960" height="202"><rect width="960" height="202" rx="14" fill="#0c1b29"/><text x="38" y="38" font-family="monospace" font-size="20" fill="#86edd5">52 WEEKS  /  {active} ACTIVE DAYS  /  {weeks} ACTIVE WEEKS</text>']
    for i,n in enumerate(levels):
        c=['#213749','#14695f','#199783','#4dd8bb','#a4f7df'][n]
        s.append(f'<rect x="{39+i//7*17}" y="{60+i%7*17}" width="14" height="14" rx="3" fill="{c}"/>')
    path='M46 67 '+' '.join(f'H{913 if y%2==0 else 46}'+(f' V{84+y*17}' if y<6 else '') for y in range(7))
    s.append('<style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style><g class="snake">')
    for j in range(6):
        s.append(f'<circle r="{6-j*.55}" fill="{"#ffb460" if j else "#fff2ce"}"><animateMotion dur="32s" begin="-{32-j*.087}s" repeatCount="indefinite" path="{path}"/></circle>')
    s.append('</g></svg>')
    svg=''.join(s)
    ET.fromstring(svg)
    Path('assets/activity.svg').write_text(svg)

if __name__=='__main__':
    owner=os.environ['GITHUB_REPOSITORY_OWNER']
    base=f'https://{owner.lower()}.github.io/'
    sync(fetch(base+'rss.xml'),base)
    draw(fetch(f'https://github.com/users/{owner}/contributions'))
