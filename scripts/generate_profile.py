"""Generate dependency-free, theme-aware artwork for the GitHub profile."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT/'contributions.json').read_text())

def status(repo, number):
    for group, label in [('merged', 'MERGED'), ('open', 'OPEN')]:
        for pr in DATA[group]:
            if pr['repo'] == repo and pr['number'] == number:
                return 'DRAFT' if group == 'open' and pr['draft'] else label
    return 'NOT LISTED'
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
        style = '''<style>
        @keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
        @keyframes travel{0%,10%{transform:translateX(0);opacity:0}20%{opacity:1}80%{opacity:1}95%,100%{transform:translateX(235px);opacity:0}}
        @keyframes stageA{0%,28%{opacity:1}33%,94%{opacity:0}100%{opacity:1}}
        @keyframes stageB{0%,30%{opacity:0}35%,60%{opacity:1}65%,100%{opacity:0}}
        @keyframes stageC{0%,62%{opacity:0}67%,94%{opacity:1}100%{opacity:0}}
        @keyframes wave{0%,100%{transform:scaleY(.45)}50%{transform:scaleY(1)}}
        .pulse{animation:pulse 3s ease-in-out infinite}
        .travel{animation:travel 6s linear infinite}
        .stageA{animation:stageA 9s linear infinite}
        .stageB{animation:stageB 9s linear infinite}
        .stageC{animation:stageC 9s linear infinite}
        .wave{animation:wave 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
        @media(prefers-reduced-motion:reduce){.pulse,.wave{animation:none}.travel,.stageA,.stageB{animation:none;opacity:0}.stageC{animation:none;opacity:1}}
        </style>'''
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
    b += text(505,80,'DUPLICATE PROMPTS / KV REUSE',10,'muted',True,600)
    for col,cls,label in [('blue','stageA','01  PREFILL LEADER'),('green','stageB','02  CHECKPOINT KV'),('purple','stageC','03  REUSE & DECODE')]:
        b += f'<g class="{cls}">'+text(505,104,label,10,col,True,600)+'</g>'
    for j,label in enumerate(['leader','follow A','follow B']):
        y=131+j*30
        b += text(505,y+10,label,10,'muted',True)
        for i in range(8):
            b += rect(574+i*34,y,26,15,'panel','line',3)
        if j==0:
            for i in range(8):
                b += rect(574+i*34,y,26,15,'blue','none',3,extra=f'class="pulse" style="animation-delay:{i*.2}s"')
        else:
            b += '<g class="stageC">'
            for i in range(8):
                b += rect(574+i*34,y,26,15,'green' if i<5 else 'purple','none',3)
            b += '</g>'
            b += '<g class="stageA">'+text(575,y+11,'waiting for checkpoint',9,'muted',True)+'</g>'
    b += text(505,234,'shared prefix → independent generation',10,'muted',True)
    b += line(28,267,872,267)
    b += text(28,287,'AI INFRASTRUCTURE / INFERENCE SYSTEMS',10,'muted',True)
    b += text(872,287,'github.com/yihong-w',10,'muted',True,extra='text-anchor="end"')
    save('header',900,300,'Yihong Wang — AI infrastructure, LLM serving and real-time voice',b)

    b = rect(.5,.5,441,235,r=12)
    b += text(22,30,'01 / LLM SERVING',11,'blue',True,600)
    b += text(420,30,'SGLANG',10,'muted',True,extra='text-anchor="end"')+line(22,45,420,45)
    b += text(22,76,'Keep inference moving.',19,weight=650)
    b += text(22,102,'KV checkpoint reuse for duplicate prompts.',12,'muted')
    b += text(22,122,'Live NGRAM prep outside the tokenizer event loop.',12,'muted')
    b += rect(22,142,398,53,'inset',r=6)
    b += text(36,163,'IDENTICAL PROMPTS',9,'muted',True)
    b += text(36,182,'leader → checkpoint → followers',12,'blue',True)
    b += text(22,218,'KV '+status('sgl-project/sglang',49147)+' · NGRAM '+status('sgl-project/sglang',63965),9,'muted',True)
    b += text(420,218,'#49147 · #63965 ↗',11,'blue',True,extra='text-anchor="end"')
    save('serving',442,236,'LLM serving — duplicate-prompt KV reuse #49147 and nonblocking live NGRAM preparation #63965',b)

    b = rect(.5,.5,441,235,r=12)
    b += text(22,30,'02 / REAL-TIME VOICE',11,'purple',True,600)
    b += text(420,30,'SGLANG-OMNI',10,'muted',True,extra='text-anchor="end"')+line(22,45,420,45)
    b += text(22,76,'Let the reply finish naturally.',19,weight=650)
    b += text(22,102,'MiniCPM-o natural finish · Haru reference cache',12,'muted')
    b += text(22,122,'Bounded reply tails and reusable voice encodings.',12,'muted')
    b += rect(22,142,398,53,'inset',r=6)
    for i,h in enumerate([7,13,20,12,25,17,9,22,14,8,18,12,6]):
        b += rect(37+i*9,169-h/2,4,h,'purple','none',2,extra=f'class="wave" style="animation-delay:{i*.12}s"')
    b += text(172,174,'input ends → reply completes',10,'purple',True)
    b += text(22,218,'MiniCPM-o '+status('sgl-project/sglang-omni',3428)+' · Haru '+status('sgl-project/sglang-omni',5462),8,'green',True,600)
    b += text(420,218,'#3428 · #5462 ↗',11,'purple',True,extra='text-anchor="end"')
    save('voice',442,236,'Real-time voice — merged MiniCPM-o natural finish #3428 and Haru reference cache #5462',b)

    for name,idx,title,sub1,sub2,col,footer,tags in [
        ('benchmarks','03 / BENCHMARKING','Trust the measurements.','vLLM: bound prompts by model vocabulary.','SGLang: isolate LoRA sampling randomness.','green','vLLM '+status('vllm-project/vllm',75949)+' · LoRA '+status('sgl-project/sglang',59232),'#75949 · #59232'),
        ('runtime','04 / RUNTIME RELIABILITY','Handle the edge cases.','Neuron: clean up cancelled streaming requests.','Hardware-independent PD balancer regressions.','blue','#36 '+status('sgl-project/sglang-neuron',36)+' · #35 '+status('sgl-project/sglang-neuron',35),'#36 · #35'),
    ]:
        b=rect(.5,.5,441,235,r=12)+text(22,30,idx,11,col,True,600)+line(22,45,420,45)
        b+=text(22,76,title,19,weight=650)+text(22,102,sub1,12,'muted')+text(22,122,sub2,12,'muted')
        b+=rect(22,142,398,53,'inset',r=6)
        if name=='benchmarks':
            for i,(label,w) in enumerate([('INPUT',70),('RNG',120),('METRICS',175)]):
                b+=text(36+i*126,159,label,9,'muted',True)
                b+=line(36+i*126,178,136+i*126,178)
                b+=rect(36+i*126,173,20+i*24,8,col,'none',3)
            b+=text(420,30,'vLLM / SGLang',10,'muted',True,extra='text-anchor="end"')
        else:
            for x,label in [(36,'REQUEST'),(174,'CANCEL'),(302,'CLEANUP')]:
                b+=text(x,173,label,11,col,True,600)
            b+=text(143,173,'→',12,'muted')+text(272,173,'→',12,'muted')
            b+=text(420,30,'SGLANG-NEURON',10,'muted',True,extra='text-anchor="end"')
        b+=text(22,218,footer,9,'muted',True)+text(420,218,tags+' ↗',11,col,True,extra='text-anchor="end"')
        save(name,442,236,title+' '+sub1+' '+sub2,b)

    b=rect(.5,.5,441,235,r=12)+text(22,30,'05 / MODEL CORRECTNESS',11,'purple',True,600)+line(22,45,420,45)
    b+=text(420,30,'SGLANG',10,'muted',True,extra='text-anchor="end"')
    b+=text(22,76,'Keep cached state correct.',19,weight=650)
    b+=text(22,102,'Refresh FoPE tables after direct weight updates.',12,'muted')
    b+=text(22,122,'Preserve buffer identity for captured CUDA graphs.',12,'muted')
    b+=rect(22,142,398,53,'inset',r=6)
    b+=text(36,163,'DIRECT UPDATE → IN-PLACE REFRESH',10,'purple',True,600)
    b+=text(36,182,'FP32 / BF16 · eager + graph replay',10,'muted',True)
    b+=text(22,218,status('sgl-project/sglang',63777),10,'green',True,600)
    b+=text(420,218,'#63777 ↗',11,'purple',True,extra='text-anchor="end"')
    save('correctness',442,236,'SGLang FoPE cache refresh after direct weight updates, '+status('sgl-project/sglang',63777)+' PR #63777',b)

    b=rect(.5,.5,441,235,r=12)+text(22,30,'06 / KV CACHE INTEGRATION',11,'green',True,600)+line(22,45,420,45)
    b+=text(420,30,'LMCACHE',10,'muted',True,extra='text-anchor="end"')
    b+=text(22,76,'Build against the right SDK.',19,weight=650)
    b+=text(22,102,'Inherit Mooncake SDK include paths and macros.',12,'muted')
    b+=text(22,122,'Match the selected SDK compiler configuration.',12,'muted')
    b+=rect(22,142,398,53,'inset',r=6)
    b+=text(36,163,'MOONCAKE SDK → NATIVE ADAPTER',10,'green',True,600)
    b+=text(36,182,'compile_commands.json · ordered -D / -U',10,'muted',True)
    b+=text(22,218,status('LMCache/LMCache',7970),10,'muted',True,600)
    b+=text(420,218,'#7970 ↗',11,'green',True,extra='text-anchor="end"')
    save('cache',442,236,'LMCache Mooncake SDK compiler configuration integration, '+status('LMCache/LMCache',7970)+' PR #7970',b)

    merged,opened=DATA['merged'],DATA['open']
    repos={p['repo'] for p in merged+opened}
    b=rect(.5,.5,899,103,r=12)
    for x,n,label,col in [(26,len(merged),'MERGED','purple'),(226,len(opened),'OPEN','green'),(426,len(repos),'REPOSITORIES','blue')]:
        b+=text(x,49,str(n),32,col,True,700)+text(x,78,label,10,'muted',True,600)
    b+=line(625,22,625,82)+text(651,42,'AI INFRA / INFERENCE',11,'muted',True,600)
    b+=text(651,65,'Updated '+DATA['updated_at'][:10],11,'muted',True)
    b+=text(651,83,'Upstream contribution log ↓',11,'text')
    save('activity',900,104,f'{len(merged)} merged AI infrastructure PRs, {len(opened)} open PRs across {len(repos)} repositories.',b)

    b = rect(.5,.5,899,103,r=12)
    b += text(24,31,'07 / OPEN SOURCE',11,'green',True,600)
    b += text(24,60,'Small changes. Careful validation. Upstream contributions.',18,weight=600)
    b += text(24,83,'Explore my pull requests in SGLang, SGLang-Omni and beyond.',12,'muted')
    b += text(866,60,'VIEW PRs ↗',11,'green',True,600,'text-anchor="end"')
    save('upstream',900,104,'Open source — explore Yihong Wang’s upstream pull requests',b)

for theme, colors in THEMES.items():
    generate(theme, colors)
