import markdown, glob, os, re
L='lab'
def md(s): return markdown.markdown(s, extensions=['tables','fenced_code'])
def order(p): a,b=os.path.basename(p).split('.'); return (int(a),int(b))
tasks=sorted(glob.glob(f'{L}/tasks/*'), key=order)
stages={1:"Build: images and Pods",2:"Release: Deployments, Jobs, Helm, Kustomize",3:"Secure: config, RBAC, limits",4:"Network: Services, Ingress, NetworkPolicy",5:"Observe: probes, logs, events, top",6:"Fix: break-and-fix drills"}
parts=['<section class="cover"><div class="brand">NexNibTech</div><h1>CKAD Confidence Lab</h1><p class="sub">Build one bookstore app. Cover every CKAD topic. Prove each task in under 6 minutes.</p><p class="meta">32 tasks · 6 stages · final 60-minute mock · runs on kind on your Mac</p></section>']
parts.append('<section class="pb">'+md(open('guide/guide.md').read())+'</section>')
parts.append('<section class="pb"><h1>Workbook: the tasks</h1><p>Do each task in the terminal with <code>./lab.sh start ID</code>. Hints are under each task; solutions are at the back of this book.</p></section>')
cur=0
for t in tasks:
    s=int(os.path.basename(t).split('.')[0])
    if s!=cur:
        cur=s; parts.append(f'<h2 class="stage pb">Stage {s}: {stages[s]}</h2>')
    task=open(f'{t}/task.md').read().replace('# Task','## Task',1)
    hints=open(f'{t}/hints.md').read().split('\n',2)[2]
    hints=re.sub(r'Still stuck.*','',hints)
    parts.append('<div class="task">'+md(task)+'<div class="hints"><b>Hints</b>'+md(hints)+'</div></div>')
parts.append('<section class="pb">'+md(open(f'{L}/mock/MOCK.md').read())+'</section>')
parts.append('<h1 class="pb">Solutions</h1>')
for t in tasks:
    parts.append('<div class="sol">'+md(open(f'{t}/solution.md').read().replace('# Solution','## Solution',1))+'</div>')
parts.append('<section class="pb">'+md(open(f'{L}/mock/SOLUTIONS.md').read())+'</section>')
css='''@page{size:A4;margin:16mm 15mm}body{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:10.5pt;line-height:1.45;color:#1b1b2f}
h1{color:#5b2a86;font-size:20pt;border-bottom:3px solid #f2a541;padding-bottom:4px}h2{color:#5b2a86;font-size:14pt;margin-top:18px}
h2.stage{background:#5b2a86;color:#fff;padding:10px 14px;border-radius:8px}.pb{page-break-before:always}
table{border-collapse:collapse;width:100%;margin:8px 0}td,th{border:1px solid #ddd;padding:4px 7px;vertical-align:top}th{background:#f4eefa;text-align:left}
pre{background:#14142b;color:#e9e9ff;padding:9px 11px;border-radius:6px;font-size:8.6pt;white-space:pre-wrap;page-break-inside:avoid}
code{font-family:Menlo,Consolas,monospace;font-size:9pt;background:#f1effa;padding:0 3px;border-radius:3px}pre code{background:none;padding:0}
.task{border:1px solid #e3d9f0;border-radius:10px;padding:2px 14px 8px;margin:12px 0;page-break-inside:avoid}
.hints{background:#fff8ec;border-left:4px solid #f2a541;padding:4px 10px;margin-top:6px;font-size:9.6pt}
.sol{border-top:2px solid #e3d9f0;margin-top:10px}
.cover{height:265mm;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(135deg,#2b1055,#7597de);color:#fff;padding:0 18mm;margin:-16mm -15mm;border-radius:0}
.cover h1{color:#fff;border:none;font-size:38pt;margin:6px 0}.cover .brand{letter-spacing:3px;font-weight:700;color:#f2a541}.cover .sub{font-size:15pt}.cover .meta{opacity:.85}'''
html=f'<!doctype html><html><head><meta charset="utf-8"><title>CKAD Confidence Lab</title><style>{css}</style></head><body>{"".join(parts)}</body></html>'
open('guide/guide.html','w').write(html)
