from pathlib import Path
import os, urllib.request, xml.etree.ElementTree as ET
from datetime import date
from html.parser import HTMLParser

def fetch(url):
    with urllib.request.urlopen(url, timeout=25) as r:
        return r.read(4000000)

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
    draw(fetch(f'https://github.com/users/{owner}/contributions'))
