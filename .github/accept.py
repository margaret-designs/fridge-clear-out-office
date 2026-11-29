"""Turn one submission issue into a recipe in recipes.json. The issue is untrusted text: only known fields are kept."""
import json, os, re

ev = json.load(open(os.environ['GITHUB_EVENT_PATH'], encoding='utf8'))
body = (ev['issue']['body'] or '').replace('\r', '')
CUIS = {'asian', 'western', 'fusion', 'dessert'}
SEAS = {'spring', 'summer', 'autumn', 'winter'}

def out(ok, msg):
    open('/tmp/reply.txt', 'w', encoding='utf8').write(msg)
    with open(os.environ['GITHUB_OUTPUT'], 'a') as f: f.write(f'ok={"true" if ok else "false"}\n')
    raise SystemExit(0)

m = re.search(r'~~~~text\n(.*?)\n~~~~(.*)', body, re.S)
if not m: out(False, '没收成：这张投稿单的格式被改过，读不出菜谱。')
text, tail = m.group(1), m.group(2)

def field(name):
    x = re.search(rf'^{name}：(.*)$', text, re.M)
    return x.group(1).strip() if x else ''
def clip(s, n): return re.sub(r'[\x00-\x1f]', ' ', s).strip()[:n]
def items(name): return [clip(x, 20) for x in field(name).split('、') if x.strip()][:12]
def block(name):
    x = re.search(rf'^{name}：\n(.*?)(?:\n\n|\Z)', text, re.M | re.S)
    return [l.strip() for l in x.group(1).split('\n') if l.strip()] if x else []
def num(pat, default, lo, hi):
    x = re.search(pat, text)
    return max(lo, min(hi, int(x.group(1)))) if x else default

rid = field('编号')
if not re.fullmatch(r'r-[0-9a-z]{6,12}', rid): out(False, '没收成：投稿编号不对。')
recs = json.load(open('recipes.json', encoding='utf8'))
if any(r['id'] == rid for r in recs): out(False, '这道菜已经在官方菜谱里了。')

ings = []
for l in block('食材')[:60]:
    l = re.sub(r'^- ', '', l); opt = l.endswith(' 可选'); l = l[:-3] if opt else l
    p = l.split(' | ', 1) if ' | ' in l else l.split(' ', 1)
    i = {'name': clip(p[0], 30), 'amount': clip(p[1], 30) if len(p) > 1 else '适量'}
    if opt: i['optional'] = True
    if i['name']: ings.append(i)
title = clip(field('菜名'), 40)
if not title or not ings: out(False, '没收成：缺菜名或食材。')
notes = clip(field('小贴士'), 300)
src = clip(re.sub(r'^\s*出处 / Source：', '', tail), 120)
if src: notes = (notes + ' ' if notes else '') + '出处：' + src
r = dict(id=rid, title=title, subtitle=clip(field('一句话'), 60), cuisine=[c for c in items('菜系') if c in CUIS],
         prepMinutes=num(r'动手 (\d{1,5}) 分钟', 10, 0, 9999), cookMinutes=num(r'烹饪 (\d{1,5}) 分钟', 10, 0, 9999),
         servings=num(r'份量：(\d{1,3}) 人份', 2, 1, 99), ingredients=ings,
         steps=[clip(re.sub(r'^\d+\. ', '', s), 600) for s in block('步骤')[:60]],
         seasons=[s for s in items('季节') if s in SEAS], festivals=items('节日'), notes=notes,
         by=ev['issue']['user']['login'])
if field('提前一晚') == '是': r['overnight'] = True
recs.append(r)
json.dump(recs, open('recipes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
out(True, f'「{title}」收进官方菜谱了，几分钟后会出现在每个人的晾衣绳上。谢谢投稿！')
