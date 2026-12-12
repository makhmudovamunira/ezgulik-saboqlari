import sys, json, urllib.parse
sys.path.insert(0,'/tmp/book')
import content as C
from orn import *
d={"lessons":C.fix(C.LESSONS),"values":C.fix(C.VALUES),"skills":C.fix(C.SKILLS),"howto":C.fix(C.HOWTO),"boxes":C.fix(C.BOXES),"credit":C.fix(C.CREDIT),"intro":C.fix(C.INTRO),"series":C.fix(C.SERIES),"quiz":C.fix(C.QUIZ)}
t=open('/home/user/ezgulik/site2_tpl.html').read()
pats=girih_pattern("gh","#3a6cc4",1.1,64,1)+girih_pattern("gw","#ffffff",1.1,64,1)+girih_pattern("gw2","#ffffff",1.1,64,.35)+girih_pattern("gg",GOLD,1.1,64,1)
ros=f'<svg class="ros" viewBox="0 0 200 200" aria-hidden="true">{rosette(100,100,96,GOLD,TURQ,POM,LAPIS)}</svg>'
st=f'<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><polygon points="{star8(13,13,12)}" fill="{GOLD}"/><circle cx="13" cy="13" r="3.5" fill="{POM}"/></svg>'
bandsvg=band(840,28,LAPIS,GOLD,TURQ,"#ffffff").replace('width="100%"','width="840"')
t=t.replace('__PATTERNS__',pats).replace('__ROSETTE__',ros).replace('__STAR__',st).replace('__BANDURL__',"data:image/svg+xml,"+urllib.parse.quote(bandsvg)).replace('__DATA__',json.dumps(d,ensure_ascii=False).replace('</','<\\/'))
open('/home/user/ezgulik/index.html','w').write(t)
