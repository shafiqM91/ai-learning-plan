"""Learning log. Claude runs this after each chat update; nobody edits the outputs by hand.
  add:   python progress/log.py add --item B1 --hours 2 --did "..." --stopped "..." --next "..." [--done] [--link URL] [--date YYYY-MM-DD]
  undo:  python progress/log.py undo          pace: python progress/log.py pace 18          rebuild: python progress/log.py build
Run with: uv run --no-project --with openpyxl python progress/log.py ...
Source of truth: progress/data.json. Generated: progress.md and tracker.xlsx."""
import argparse,datetime as d,json,math,pathlib
R=pathlib.Path(__file__).resolve().parent; F=R/'data.json'
ap=argparse.ArgumentParser(); ap.add_argument('cmd',choices=['add','undo','pace','build']); ap.add_argument('value',nargs='?',type=float)
for a in('item','did','stopped','next','link','date','today'): ap.add_argument('--'+a,default='')
ap.add_argument('--hours',type=float,default=0); ap.add_argument('--done',action='store_true'); ap.add_argument('--out',default=str(R.parent)); ap.add_argument('--data',default=str(F))
A=ap.parse_args(); F=pathlib.Path(A.data); D=json.loads(F.read_text('utf8')); I={i['id']:i for i in D['items']}
today=d.date.fromisoformat(A.today) if A.today else d.date.today()
if A.cmd=='add':
    if A.item not in I: raise SystemExit('Unknown item '+A.item+'. Use one of: '+', '.join(I))
    if not 0<=A.hours<=16: raise SystemExit('Hours must be 0 to 16')
    D['log'].append(dict(date=A.date or today.isoformat(),item=A.item,hours=A.hours,did=A.did,stopped=A.stopped,next=A.next,link=A.link,done=A.done))
elif A.cmd=='undo': print('Removed:',D['log'].pop() if D['log'] else 'nothing')
elif A.cmd=='pace':
    if not A.value or not 1<=A.value<=60: raise SystemExit('Pace must be 1 to 60 hours a week')
    D['pace']=A.value
F.write_text(json.dumps(D,indent=1,ensure_ascii=False),'utf8')
L=sorted(D['log'],key=lambda x:x['date']); start=d.date.fromisoformat(D['start'])
done={x['item'] for x in L if x['done']}; spent={k:sum(x['hours'] for x in L if x['item']==k) for k in I}
# A finished item needs 0 more hours. An unfinished one always keeps at least 1 hour.
left={k:0 if k in done else max(i['hours']-spent[k],1) for k,i in I.items()}
total=sum(i['hours'] for i in I.values()); rem=sum(left.values())
fin=lambda base,h,p:base+d.timedelta(math.ceil(round(h/p*7,6))-1)
base=max(start,today+d.timedelta(1) if L and L[-1]['date']>=today.isoformat() else today)
orig=fin(start,total,D['base_pace']); new=fin(base,rem,D['pace']) if rem else today
f=lambda x:f'{x.day} {x:%b %Y}'; diff=(orig-new).days
status='on the original date' if diff==0 else f'{abs(diff)} days '+('early' if diff>0 else 'later than planned')
state=lambda k:'Done' if k in done else 'In progress' if any(x['item']==k for x in L) else ''
week=[x for x in L if d.date.fromisoformat(x['date'])>today-d.timedelta(7)]
cur=next((i for i in D['items'] if i['id'] not in done),None); last=L[-1] if L else None
M=['# My progress','',f'Updated {f(today)}. Tell Claude what you did and where you stopped; this page updates itself.','','## Start here next','']
M+=[f"**{last['next'] or 'Continue: '+(cur['name'] if cur else 'all finished')}**",'',f"You stopped at: {last['stopped'] or 'not noted'} ({I[last['item']]['name']}, {f(d.date.fromisoformat(last['date']))})"] if last else [f"**{cur['name']}**",'','Nothing logged yet.']
if last and last['link']: M+=['',f"Link: <{last['link']}>"]
M+=['','## Finish date','','| | |','|---|---|',f'| At {D["pace"]:g} hours a week | **{f(new)}** ({status}) |',f'| Work left | {rem:g} of {total:g} planned hours |',f'| Finished | {len(done)} of {len(I)} items |',f'| Hours logged | {sum(spent.values()):g} in total, {sum(x["hours"] for x in week):g} in the last 7 days |','','## Plan','','| Week | Starts | Item | Planned | Spent | Status |','|---|---|---|---|---|---|']
wk=lambda i:start+d.timedelta(7*(i['week']-1))
M+=[f"| {i['week']} | {f(wk(i))[:-5]} | {i['name']} | {i['hours']:g} h | {spent[i['id']]:g} h | {state(i['id'])} |" for i in D['items']]
M+=['','## Diary','','| Date | Hours | Item | Did | Stopped at |','|---|---|---|---|---|']+[f"| {f(d.date.fromisoformat(x['date']))} | {x['hours']:g} | {I[x['item']]['name']} | {x['did']} | {x['stopped']} |" for x in reversed(L)]
O=pathlib.Path(A.out); (O/'progress.md').write_text('\n'.join(M)+'\n','utf8')
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font,PatternFill
except ImportError:
    print(f'finish {new} | {status} | left {rem:g}/{total:g} | progress.md updated. tracker.xlsx skipped: openpyxl is not installed'); raise SystemExit(0)
wb=Workbook(); t=wb.active; t.title='Summary'
for r in [('Learning tracker',None),('Updated',today),('Finish date',new),('Original finish date',orig),('Compared with plan',status),('Hours a week',D['pace']),('Planned hours left',rem),('Hours logged',sum(spent.values())),('Items finished',f'{len(done)} of {len(I)}'),('Next',last['next'] if last else cur['name']),('Made by Claude from chat updates. Edits here are overwritten.',None)]: t.append(r)
t['A1'].font=Font(bold=True,size=16)
for c in('B2','B3','B4'): t[c].number_format='d mmm yyyy'
def sheet(n,h,rows,w):
    s=wb.create_sheet(n); s.append(h)
    for r in rows: s.append(r)
    for c,x in zip(s[1],w): c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F6B4A'); s.column_dimensions[c.column_letter].width=x
    for r in s.iter_rows(min_row=2):
        for c in r:
            if isinstance(c.value,d.date): c.number_format='d mmm yyyy'
    s.freeze_panes='A2'
sheet('Log',['Date','Hours','Item','Did','Stopped at','Next','Link','Finished'],[(d.date.fromisoformat(x['date']),x['hours'],I[x['item']]['name'],x['did'],x['stopped'],x['next'],x['link'],'yes' if x['done'] else '') for x in L],[14,8,44,44,44,44,30,10])
sheet('Plan',['Week','Starts','Item','Planned hours','Spent','Status'],[(i['week'],wk(i),i['name'],i['hours'],spent[i['id']],state(i['id'])) for i in D['items']],[8,14,60,14,8,14])
t.column_dimensions['A'].width=30; t.column_dimensions['B'].width=44; wb.save(O/'tracker.xlsx')
print(f'finish {new} | original {orig} | {status} | left {rem:g}/{total:g} | done {len(done)}/{len(I)}')
