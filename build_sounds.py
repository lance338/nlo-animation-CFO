"""Copies the Sound Lab's source files into sounds/ and writes sounds/sounds.json.
Sources: the Neelo Sound Library (lance338/nlo-sound-library) and the picks made in the
drag and drop Sound Lab (lance338/dnd-neelo, audio/lab/picks.json). Run only to refresh the set."""
import json,os,re,subprocess,shutil,sys
LIB=sys.argv[1] if len(sys.argv)>1 else '../lance338/nlo-sound-library'
DND=sys.argv[2] if len(sys.argv)>2 else '../lance338/dnd-neelo'
lib=json.load(open(f'{LIB}/library.json')); desc={}
for t in lib['tabs']:
    for s in t['sections']:
        for it in s['items']:
            for b in it.get('btns',[]): desc[b['k']]=(t['name'],it['title'],b['label'],b.get('desc',''))
picks=json.load(open(f'{DND}/audio/lab/picks.json')); idx=json.load(open(f'{DND}/audio/lab/index.json'))
def L(k,label=None):
    t,title,lab,d=desc[k]; return dict(file=k,src=f'{LIB}/sounds/{k}',label=label or f'{lab}',source=f'Sound Library, {t}',desc=d)
def D(event,label,trim=None):
    ch=picks['sfx-'+event].get('chosen')
    if ch in('a','b',None): p=f'{DND}/audio/dnd/dnd-{event}-{ch or "a"}.mp3'; what=f'built-in {(ch or "a").upper()}'
    else: p=f'{DND}/'+idx[ch]; what='chosen take'
    return dict(file='dndlab-'+os.path.basename(p),src=p,label=label,source=f'Drag and drop Sound Lab pick ({what})',desc='',trim=trim)
SRC='sounds/src'   # new ElevenLabs takes made for this lab, kept here so the set can be rebuilt
def G(k,label,d): return dict(file=f'cfo-catch-{k}.mp3',src=f'{SRC}/catch-{k}.mp3',label=label,source='New take (ElevenLabs)',desc=d)
SLOTS=[
 dict(id='catch',t='Item catch',d='Plays when the player catches an item. Soak in, pop and praise, catch line and bubble all use it.',opts=[G('fourth','Mario style fourth','Two bright notes a fourth apart, the second over the first ring, like the Mario coin.'),dict(file='cfo-catch-marimba-1.mp3',src=f'{SRC}/catch-marimba-1.wav',label='Warm marimba fourth A',source='New take (ElevenLabs)',desc='Two cozy wooden marimba notes a fourth apart.'),dict(file='cfo-catch-marimba-2.mp3',src=f'{SRC}/catch-marimba-2.wav',label='Warm marimba fourth B',source='New take (ElevenLabs)',desc='Two cozy wooden marimba notes a fourth apart.'),dict(file='cfo-catch-marimba-3.mp3',src=f'{SRC}/catch-marimba-3.wav',label='Warm marimba fourth C',source='New take (ElevenLabs)',desc='Two cozy wooden marimba notes a fourth apart.'),dict(file='cfo-catch-marimba-4.mp3',src=f'{SRC}/catch-marimba-4.wav',label='Warm marimba fourth D',source='New take (ElevenLabs)',desc='Two cozy wooden marimba notes a fourth apart.'),dict(file='cfo-catch-magic-1.mp3',src=f'{SRC}/catch-magic-1.wav',label='Magic sparkle A',source='New take (ElevenLabs)',desc='Two bright celesta notes with a tiny twinkle after.'),dict(file='cfo-catch-magic-2.mp3',src=f'{SRC}/catch-magic-2.wav',label='Magic sparkle B',source='New take (ElevenLabs)',desc='Two bright celesta notes with a tiny twinkle after.'),dict(file='cfo-catch-magic-3.mp3',src=f'{SRC}/catch-magic-3.wav',label='Magic sparkle C',source='New take (ElevenLabs)',desc='Two bright celesta notes with a tiny twinkle after.'),dict(file='cfo-catch-magic-4.mp3',src=f'{SRC}/catch-magic-4.wav',label='Magic sparkle D',source='New take (ElevenLabs)',desc='Two bright celesta notes with a tiny twinkle after.'),dict(file='cfo-catch-bounce-1.mp3',src=f'{SRC}/catch-bounce-1.wav',label='Bouncy glide A',source='New take (ElevenLabs)',desc='A springy rising bloop that lands on a happy chime.'),dict(file='cfo-catch-bounce-2.mp3',src=f'{SRC}/catch-bounce-2.wav',label='Bouncy glide B',source='New take (ElevenLabs)',desc='A springy rising bloop that lands on a happy chime.'),dict(file='cfo-catch-bounce-3.mp3',src=f'{SRC}/catch-bounce-3.wav',label='Bouncy glide C',source='New take (ElevenLabs)',desc='A springy rising bloop that lands on a happy chime.'),dict(file='cfo-catch-bounce-4.mp3',src=f'{SRC}/catch-bounce-4.wav',label='Bouncy glide D',source='New take (ElevenLabs)',desc='A springy rising bloop that lands on a happy chime.'),dict(file='cfo-catch-chip-1.mp3',src=f'{SRC}/catch-chip-1.wav',label='8-bit fourth A',source='New take (ElevenLabs)',desc='Two crisp retro game notes a fourth apart.'),dict(file='cfo-catch-chip-2.mp3',src=f'{SRC}/catch-chip-2.wav',label='8-bit fourth B',source='New take (ElevenLabs)',desc='Two crisp retro game notes a fourth apart.'),dict(file='cfo-catch-chip-3.mp3',src=f'{SRC}/catch-chip-3.wav',label='8-bit fourth C',source='New take (ElevenLabs)',desc='Two crisp retro game notes a fourth apart.'),dict(file='cfo-catch-chip-4.mp3',src=f'{SRC}/catch-chip-4.wav',label='8-bit fourth D',source='New take (ElevenLabs)',desc='Two crisp retro game notes a fourth apart.')]),
 dict(id='coin',t='Coin catch',d='Plays when the player catches a coin.',opts=[L('coin-F-marimba-3-note-a.mp3','Marimba 3 note A'),L('coin-F-marimba-3-note-b.mp3','Marimba 3 note B'),L('coin-M-major-arpeggio-a.mp3','Major arpeggio A'),L('coin-M-major-arpeggio-b.mp3','Major arpeggio B'),L('coin-L-fast-fourth-a.mp3','Fast fourth'),L('coin-C-two-note-rise-a.mp3','Two note rise'),L('coin-I-marimba-sparkle-b.mp3','Marimba sparkle')]),
 dict(id='bonk',t='Hazard hit',d='Plays when a hazard hits the player.',opts=[L('cfo-bonk-A.mp3'),L('cfo-bonk-B.mp3')]),
 dict(id='bubble',t='Bubble pop',d='Plays when the bubble around a special item pops.',opts=[L('ui-tap-B-bubble-pop-b.mp3','Bubble pop'),L('npc-pop-A-bubble-boing-a.mp3','Bubble boing'),D('poof','Clean up poof',1.2)]),
 dict(id='powerup',t='Star power on',d='Plays when the crystal is caught and star power starts.',opts=[L('cfo-powerup-A.mp3'),L('cfo-powerup-B.mp3'),D('powerup','Machine powers on',1.6),D('ignite','Lantern lights',2.4)]),
 dict(id='timer',t='Star power ending',d='Plays in the last moments of star power.',opts=[L('cfo-timer-A.mp3'),L('cfo-timer-B.mp3')]),
 dict(id='hazpop',t='Hazard pops',d='Plays when a hazard touches the player during star power and pops.',opts=[D('poof','Clean up poof',1.2),L('chest-burst-A-wooden-pop-a.mp3','Wooden pop'),L('npc-pop-C-rubber-squeak-a.mp3','Rubber squeak')]),
 dict(id='finish',t='Round complete',d='Plays on the round complete celebration.',opts=[L('victory-B-4s-bouncy-fanfare-a.mp3','Bouncy fanfare'),L('victory-F-4s-bouncy-fanfare-2-a.mp3','Bouncy fanfare 2'),L('victory-REF-celebration-original.mp3','Celebration (reference)')]),
 dict(id='cheer',t='Nova cheer',d='Plays just after the round complete jingle starts.',opts=[L('cfo-nova-cheer-A.mp3'),L('cfo-nova-cheer-B.mp3')],default='off'),
]
TARGET,LIMIT=-16.5,0.79   # -16.5 LUFS integrated; limiter ceiling 0.79 keeps true peak at or under -1.8 dBTP
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def lufs(p):
    """Integrated loudness and true peak. Clips shorter than 4 s are looped for the reading, since the meter needs time to settle."""
    n=max(0,int(4/max(dur(p),0.05)))
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-stream_loop',str(n),'-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    tail=o[o.rindex('Summary:'):]
    return float(re.search(r'I:\s+([-\d.]+) LUFS',tail).group(1)),float(re.search(r'Peak:\s+([-\d.inf]+) dBFS',tail).group(1))
def normalize(src,dst,trim=None):
    """One fixed gain to the target, then a peak limiter. No compression."""
    tmp=dst+'.src.wav'; cut=['-t',str(trim),'-af',f'afade=t=out:st={trim-0.08}:d=0.08'] if trim else []
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src]+cut+['-ac','1','-ar','44100',tmp],check=True)
    i0,_=lufs(tmp); g=TARGET-i0
    for _ in range(3):   # the limiter can pull loudness down on peaky clips, so nudge the gain and re-check
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-af',f'volume={g:.2f}dB,alimiter=limit={LIMIT}:attack=3:release=60:level=false','-ac','1','-ar','44100','-b:a','128k',dst],check=True)
        i1,p1=lufs(dst)
        if abs(i1-TARGET)<=0.3: break
        g+=TARGET-i1
    os.remove(tmp); return i0,i1,p1
out=[]
for s in SLOTS:
    for o in s['opts']:
        i0,i1,p1=normalize(o['src'],'sounds/'+o['file'],o.get('trim'))
        o['gain']=1; o['lufs']=round(i1,1); o['peak']=round(p1,1); o['id']=os.path.splitext(o['file'])[0]; o.pop('src'); o.pop('trim',None)
        print(f"{o['file'][:44]:44s} {i0:6.1f} -> {i1:6.1f} LUFS  peak {p1:5.1f} dBTP  {'ok' if abs(i1-TARGET)<=1 and p1<=-1.5 else 'CHECK'}")
    s.setdefault('default',s['opts'][0]['id']); out.append(s)
json.dump(out,open('sounds/sounds.json','w'),indent=1)
