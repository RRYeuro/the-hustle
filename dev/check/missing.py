"""Can you still get to everything? Real taps, phone and laptop. Run before every update: python3 dev/check/missing.py
Each line: name | put the life in this spot (js) | start page | taps (regex, in order) | what has to be on screen at the end."""
import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from life import *
from playwright.sync_api import sync_playwright
BASE=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base.js')).read()
A=r"""
Hits|S.at=4|str|^Kingz|Ask for a hit.*Pay for a hit
Gang respect|S.at=4|str|^Kingz|Cookout.*Pay respects.*Run with their guys.*Squash
Take a block|S.at=4|str|^Kingz|Take block.*Go to war
Bodyguard|X8().hit={by:S.crews[0].id,due:S.day+4,str:10};X8().bg=0|beef||Bodyguard \$2,500
Stolen goods|S.loot=[{k:'phone',v:200,w:'p',d:S.day}]|bag|^Stolen goods|Unlock a phone.*Ditch it all
Last Big Deal||rob|Last Big Deal|Make the deal
Heists||rob|^Heists|Plan it
Runner bond|S.workers[0].jail={d:S.day,out:0,bail:500}|beef|^Runners;^Help|bond|books
Runners||beef|^Runners|Collect all.*Ask around
Soldiers||beef|^Your soldiers;^Who wants|Put (him|her) on
Crew Ops||beef|^Crew Ops|Robbery ring.*Muscle
Plugs||beef|^Plugs|Lil Dre
Kid||beef|^Family;Maya|homework
Parents||beef|^Your people|Bless with a car
Court bill|S.crt={amt:900,due:S.day+6}|phone:modern|Bills, credit|Court costs.*Payment plan
Loans||phone:modern|Bills, credit;^Borrow|Mr\. Vince
Credit||phone:modern|Bills, credit;^Credit|Credit score
Bills||phone:modern|Bills, credit;^Bills|Rent
Girl||phone:contacts|Your girl|Take out.*Gift.*Propose
Debtors|S.dtr=[{n:'Wes',amt:200,owe:260,due:S.day-1,late:0,try:0}]|phone:contacts|^Manage people|Wes owes
Friend texts||phone:messages|^K ?Kev|kick it
Friend set up|S.friends=[{name:'Kiki',trait:Object.keys(FTRAITS)[0],close:70,role:'setup'}]|phone:contacts|Kiki|Set somebody up
Runner contact||phone:contacts|Lil Dev;^Money, product|Lil Dev
Crew contact||phone:contacts|Crew . loyalty;^Jobs, pay|Loyalty.*Trust
Own it|S.at=5|place:mall|^Look;Own it|Mansion
Impound|S.imp={car:'civic',d:S.day-4}|block||Impound lot
Parole|startParole()|block||officer
Rival|S.rv={n:'Big Tone',pw:40,scout:0,truce:0}|str||Scout \$200
Managers||str||Street lieutenant.*Accountant
Out of town||str|^Out of town|La Marea
Case file||crew|^Case file|Ask a lawyer
Endings||crew|^How it ends|Kingpin
Settings||crew|^.{0,4}Settings|Full screen
School||crew|^School and work|college
Ball out|S.at=5|place:mall|^Look|Custom shop.*jeweler
Where you stay|S.at=5|place:realty|Where you stay|Mansion
Shops for sale|S.at=5|place:realty||Shops for sale
Guns|S.at=2|place:tire|^Handguns|Pistol
Sleep and wait||place:home|Wait|Till
Trap house|S.at=0;S.traps={0:{d:S.day,w:null}}|block||Eastside trap.*Run it
Lawyer|S.at=5|place:lawyer||Keep him on call
Dev menu|setTimeout(devPanel,50)|block||Search (8|9|1\d)\d\d? ?|Set your numbers
House first time|S.home='family';S.hm383=0;setTimeout(()=>L383.open('hall'),60)|block||.
Casino||map||🎰
Airport||map||✈
"""
VIS="()=>{const m=document.getElementById('modal');const p=document.querySelector('#ph332');const q=m&&!m.hidden?m:p&&!p.hidden?p:document.getElementById('pane');return q}"
def run(p,mob):
  b=p.chromium.launch();bad=[]
  for l in A.strip().split('\n'):
    if sys.argv[1:] and sys.argv[1].lower() not in l.lower():continue
    parts=l.split('|');name,js,page=parts[:3];taps=parts[3].split(';') if parts[3] else [];want='|'.join(parts[4:])
    pg,J=life(b,390 if mob else 1280,844 if mob else 800,mob,'tank');why=''
    try:
      J(BASE);J("()=>{%s}"%js)
      J("""(t)=>{document.getElementById('modal').hidden=true;const[a,b]=t.split(':');if(a==='place'){tab='move';render();openPlace(b)}else if(a==='own'){L320.show?L320.show():0}else{tab=a==='map'?'move':a;render();if(b)document.querySelector('#ph332 [data-rph="'+b+'"]').click()}}""",page)
      for t in taps+['']:
        pg.wait_for_timeout(450);J("()=>{const m=document.getElementById('modal');if(!m.hidden&&/^.{0,4}(SEASON|STORY|Season|Story)/.test(m.innerText.trim()))m.hidden=true}")
        if not t:break
        r=pg.evaluate_handle("(t)=>{const q=(%s)();return [...q.querySelectorAll('button,summary,[role=button]')].find(e=>e.getClientRects().length&&!e.disabled&&new RegExp(t,'i').test((e.innerText||e.textContent||'').replace(/\\s+/g,' ').trim()))||null}"%VIS,t).as_element()
        if not r:why=f'no button "{t}"';break
        r.scroll_into_view_if_needed(timeout=2000);r.click(timeout=9000)
      if not why:
        x=J("()=>{const q=(%s)();return (q.innerText+' '+(document.querySelector('#fs274,#o320')||{innerText:''}).innerText).replace(/\\s+/g,' ')}"%VIS)
        if not re.search(want,x,re.I):why='not on screen: '+want+' | saw: '+x[:160]
    except Exception as e:why=str(e).split('\n')[0][:160]
    if why:bad.append(name);print('  MISSING' ,'phone ' if mob else 'laptop',name,'->',why,flush=True)
    pg.close()
  return bad
with sync_playwright() as p:
  a=run(p,True)+run(p,False)
  print('MISSING CHECK:', 'ALL GOOD' if not a else f'{len(a)} problems',[e[:160] for e in sorted(set(errs))[:5]])
