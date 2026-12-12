import subprocess,json,re,sys
f=sys.argv[1]
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
pages={}
for p in range(1,n+1):
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),f,'-'],capture_output=True,text=True).stdout
    for m in re.findall(r'@@([a-z\-]+)',t): pages.setdefault(m,p)
print(n,pages); json.dump(pages,open('/tmp/book/pages.json','w'))
