"""Generate dependency-free, theme-aware artwork for the GitHub profile."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
THEMES = {
    'dark': dict(bg='#0d1117', panel='#161b22', inset='#090e15', line='#30363d', text='#e6edf3', muted='#919ba8', blue='#79b8ff', green='#56d6a0', purple='#c5a0ff'),
    'light': dict(bg='#ffffff', panel='#f6f8fa', inset='#f0f4f8', line='#d0d7de', text='#1f2937', muted='#596775', blue='#0969da', green='#087f5b', purple='#8250df'),
}

def generate(theme, c):
    def rect(x,y,w,h,fill='bg',stroke='line',r=10,extra=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c.get(fill,fill)}" stroke="{c.get(stroke,stroke)}" {extra}/>'
    def text(x,y,s,size=13,color='text',mono=False,weight=400,extra=''):
        font = 'monospace' if mono else '-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'
        return f'<text x="{x}" y="{y}" fill="{c[color]}" font-family="{font}" font-size="{size}" font-weight="{weight}" {extra}>{escape(s)}</text>'
    def line(x1,y1,x2,y2):
        return f'<path d="M{x1} {y1}H{x2}" stroke="{c["line"]}"/>' if y1==y2 else f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c["line"]}"/>'
    def save(name,w,h,title,body):
        style = '<style>@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}.pulse{animation:pulse 3s ease-in-out infinite}@media(prefers-reduced-motion:reduce){.pulse{animation:none;opacity:1}}</style>'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{style}{body}</svg>\n'
        (ROOT/'assets'/f'{name}-{theme}.svg').write_text(svg)

    b = rect(.5,.5,899,299,r=12)
    b += rect(1,1,898,36,'panel','none',11) + line(1,37,899,37)
    for x,fill in [(22,'#f07878'),(39,'#e6b45d'),(56,'#56c68a')]:
        b += f'<circle cx="{x}" cy="19" r="4.5" fill="{fill}"/>'
    b += text(450,23,'yihong-w / ai-infrastructure',11,'muted',True,extra='text-anchor="middle"')
    b += text(28,72,'$ whoami',12,'green',True)
    b += text(28,111,'Yihong Wang',30,weight=700)
    b += text(28,138,'AI infrastructure · LLM serving · Real-time voice',13,'muted')
    b += line(28,158,454,158)
    for y,k,v,col in [(184,'serving','SGLang · scheduling · KV cache','blue'),(210,'voice','SGLang-Omni · streaming inference','purple'),(236,'method','Benchmark · validate · contribute','text')]:
        b += text(28,y,k,11,'muted',True)+text(102,y,v,11,col,True)
    b += rect(487,57,385,194,'inset',r=8)
    b += text(505,80,'REUSE WORK. KEEP TOKENS FLOWING.',10,'muted',True,600)
    for x,label,col in [(507,'PREFILL','blue'),(627,'KV CACHE','green'),(747,'DECODE','purple')]:
        b += rect(x,111,102,40,'panel',col,6)+text(x+51,135,label,11,col,True,600,'text-anchor="middle"')
    b += text(613,136,'›',19,'muted')+text(733,136,'›',19,'muted')
    for i in range(10):
        b += rect(507+i*34,175,25,13,'blue' if i<3 else 'green' if i<7 else 'purple','none',3,extra=f'class="pulse" style="animation-delay:{i*.15}s"')
    b += text(507,222,'prefill → checkpoint → cache reuse',10,'muted',True)
    b += line(28,267,872,267)
    b += text(28,287,'OPEN SOURCE / SYSTEMS / EXPERIMENTS',10,'muted',True)
    b += text(872,287,'github.com/yihong-w',10,'muted',True,extra='text-anchor="end"')
    save('header',900,300,'Yihong Wang — AI infrastructure, LLM serving and real-time voice',b)

    b = rect(.5,.5,441,235,r=12)
    b += text(22,30,'01 / LLM SERVING',11,'blue',True,600)
    b += text(420,30,'SGLANG',10,'muted',True,extra='text-anchor="end"')+line(22,45,420,45)
    b += text(22,76,'Make repeated work reusable.',19,weight=650)
    b += text(22,102,'Defer duplicate prompts until the first request',12,'muted')
    b += text(22,122,'checkpoints KV, then reuse the radix cache.',12,'muted')
    b += rect(22,142,398,53,'inset',r=6)
    b += text(36,163,'IDENTICAL PROMPTS',9,'muted',True)
    b += text(36,182,'leader → checkpoint → followers',12,'blue',True)
    b += text(22,218,'Scheduler proposal · GPU benchmarks',11,'muted')
    b += text(420,218,'#49147 ↗',11,'blue',True,extra='text-anchor="end"')
    save('serving',442,236,'LLM serving — duplicate-prompt KV reuse proposal, SGLang PR #49147',b)

    b = rect(.5,.5,441,235,r=12)
    b += text(22,30,'02 / REAL-TIME VOICE',11,'purple',True,600)
    b += text(420,30,'SGLANG-OMNI',10,'muted',True,extra='text-anchor="end"')+line(22,45,420,45)
    b += text(22,76,'Let the reply finish naturally.',19,weight=650)
    b += text(22,102,'Opt-in natural finish for MiniCPM-o replies',12,'muted')
    b += text(22,122,'after client input ends, with a bounded tail.',12,'muted')
    b += rect(22,142,398,53,'inset',r=6)
    for i,h in enumerate([7,13,20,12,25,17,9,22,14,8,18,12,6]):
        b += rect(37+i*9,169-h/2,4,h,'purple','none',2)
    b += text(172,174,'input ends → reply completes',10,'purple',True)
    b += text(22,218,'Merged upstream · protocol & session tests',11,'muted')
    b += text(420,218,'#3428 ↗',11,'purple',True,extra='text-anchor="end"')
    save('voice',442,236,'Real-time voice — bounded natural reply completion, merged SGLang-Omni PR #3428',b)

    b = rect(.5,.5,899,103,r=12)
    b += text(24,31,'03 / OPEN SOURCE',11,'green',True,600)
    b += text(24,60,'Small changes. Careful validation. Upstream contributions.',18,weight=600)
    b += text(24,83,'Explore my pull requests in SGLang, SGLang-Omni and beyond.',12,'muted')
    b += text(866,60,'VIEW PRs ↗',11,'green',True,600,'text-anchor="end"')
    save('upstream',900,104,'Open source — explore Yihong Wang’s upstream pull requests',b)

for theme, colors in THEMES.items():
    generate(theme, colors)
