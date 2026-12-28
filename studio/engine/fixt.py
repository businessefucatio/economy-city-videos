import json,sys
d=json.load(open('timing.json'))
for l in d['lines']:
    w=l['words']; i=0
    while i<len(w)-1:
        if w[i+1][1]<=w[i][1]+.03:   # bad run: spread until a later word that is clearly after
            j=i+1
            while j<len(w) and w[j][1]<=w[i][1]+.09*(j-i): j+=1
            a=w[i][1]; e=w[j][1] if j<len(w) else l['start']+l['dur']; n=j-i
            for q in range(n): w[i+q][1]=a+(e-a)*q/n; w[i+q][2]=a+(e-a)*(q+1)/n
            print('fixed',l['key'],[(x[0],round(x[1],2)) for x in w[i:j+1]]); i=j
        else: i+=1
json.dump(d,open('timing.json','w'))
