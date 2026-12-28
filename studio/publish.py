#!/usr/bin/env python3
"""Posting list tool. Run from the repo root. Times are Europe/London.
 python3 studio/publish.py status                      what is loaded and which slots are empty
 python3 studio/publish.py add N --caption "..." --tags "#storytime #money #truestory" --thumb MS --title "YouTube title" --story "one line"
   copies studio/work/epN/final.mp4 into the repo, gives it the next empty Instagram slot and the next empty YouTube day, commits, pushes and checks the link.
 python3 studio/publish.py requeue ID                  move an Instagram entry whose post failed to the next empty slot (only after checking it is NOT live)"""
import sys,json,os,shutil,subprocess as sp,argparse,time,datetime as d
from zoneinfo import ZoneInfo
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); Q="queue.json"; S=["09:00","12:00","15:00","18:00","21:00"]
B="https://raw.githubusercontent.com/businessefucatio/economy-city-videos/videos/"; now=lambda:d.datetime.now(ZoneInfo("Europe/London")).replace(tzinfo=None)
load=lambda:json.load(open(Q))
def sh(*a,ok=False): r=sp.run(a,capture_output=True,text=True); (ok or r.returncode==0) or sys.exit(" ".join(a)+"\n"+r.stderr); return r
def pull(): sh("git","fetch","--depth","1","origin","videos"); sh("git","reset","-q","--mixed","origin/videos"); sh("git","checkout","origin/videos","--",Q,"studio/topics.txt"); 
def free(posts,plat,slots):
    used={(p["date"],p["slot"]) for p in posts if p["platform"]==plat}; t=now()+d.timedelta(hours=1); day=t.date()
    while True:
        for s in slots:
            if (str(day),s) not in used and d.datetime.combine(day,d.time.fromisoformat(s))-d.timedelta(minutes=15)>t: return str(day),s
        day+=d.timedelta(days=1)
def push(files,msg):
    sh("git","add","--sparse",*files)
    sh("git","commit","-qm",msg); 
    for i in range(4):
        if sp.run(["git","push","-q","origin","HEAD:videos"]).returncode==0: return
        time.sleep(2**(i+1))
    sys.exit("push failed")
a=argparse.ArgumentParser(); a.add_argument("cmd"); a.add_argument("n",nargs="?"); [a.add_argument("--"+x) for x in("caption","tags","thumb","title","story")]; a=a.parse_args()
if a.cmd=="status":
    sh("git","fetch","--depth","1","origin","videos"); q=json.loads(sh("git","show","origin/videos:"+Q).stdout)["posts"]; t=now(); print("now",t.strftime("%Y-%m-%d %H:%M"))
    up=[p for p in q if d.datetime.fromisoformat(p["date"]+"T"+p["slot"])>t]
    for k in("instagram","youtube"): print(k,"waiting:",sum(p["platform"]==k for p in up),"next empty:",free(q,k,S if k=="instagram" else ["18:00"]))
    print("next episode number:",max(int("".join(c for c in p["id"] if c.isdigit())) for p in q+[{"id":"111"}])+1)
elif a.cmd=="requeue":
    pull(); q=load(); p=next(p for p in q["posts"] if p["id"]==a.n and p["platform"]=="instagram"); q["posts"].remove(p); p["date"],p["slot"]=free(q["posts"],"instagram",S); q["posts"].append(p); json.dump(q,open(Q,"w"),ensure_ascii=False,indent=1); push([Q],"Requeue "+a.n); print("moved to",p["date"],p["slot"])
elif a.cmd=="add":
    assert a.n.isdigit() and a.caption and a.tags and a.title and a.story and a.thumb
    src=f"studio/work/ep{a.n}/final.mp4"; dur=float(sp.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
    assert 45<dur<175,f"length {dur}"; assert len(a.caption)<=60 and len(a.title)<=90; assert os.path.getsize(src)<95e6
    pull(); q=load(); i="ep"+a.n; assert not any(p["id"]==i for p in q["posts"]),"already in the list"
    f=f"ep{a.n}-bleeped.mp4"; shutil.copy(src,f); 
    x,y=free(q["posts"],"instagram",S); q["posts"].append(dict(platform="instagram",date=x,slot=y,id=i,video_url=B+f,caption=a.caption+"\n\n"+a.tags,thumb_offset=int(a.thumb)))
    yx,yy=free(q["posts"],"youtube",["18:00"]); q["posts"].append(dict(platform="youtube",date=yx,slot=yy,id=i,video_url=B+f,title=a.title.replace(" #shorts","")+" #shorts",description="A true story from Economy City. Made with AI animation.\n\n#storytime #truestory #shorts"))
    json.dump(q,open(Q,"w"),ensure_ascii=False,indent=1); open("studio/topics.txt","a").write(f"{a.n}: {a.story}\n"); push([f,Q,"studio/topics.txt"],"Add "+i)
    for _ in range(10):
        c=sp.run(["curl","-sIL","-o","/dev/null","-w","%{http_code}",B+f],capture_output=True,text=True).stdout
        if c=="200": break
        time.sleep(6)
    print("link",c,"| Instagram",x,y,"| YouTube",yx,yy)
