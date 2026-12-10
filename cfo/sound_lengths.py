"""Adds 'dur' (seconds until the sound fades below -40 dBFS) to each option in sounds/sounds.json.
The game uses it to wait for the catch sound to finish before the round-complete music starts."""
import json,subprocess,array
def audible(path,floor=0.01):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-f','s16le','-ac','1','-ar','44100','-'],capture_output=True,check=True).stdout
    a=array.array('h',raw); lim=int(32767*floor); last=0
    for i in range(len(a)-1,-1,-1):
        if abs(a[i])>lim: last=i; break
    return round(last/44100,2)
j=json.load(open('sounds/sounds.json'))
for s in j:
    for o in s['opts']: o['dur']=audible('sounds/'+o['file'])
json.dump(j,open('sounds/sounds.json','w'),indent=1)
if __name__=='__main__':
    for s in j:
        if s['id']=='catch': print([(o['label'],o['dur']) for o in s['opts']])
