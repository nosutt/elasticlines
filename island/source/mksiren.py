"""An air-raid siren from scratch: two rings of ports on one spinning rotor, a horn, air noise, a second siren far away, and the city's echo."""
import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;D=40;t=np.arange(SR*D)/SR;rng=np.random.default_rng(5)
def rotor(t,power):   # the motor pulls toward full speed while it is on; the heavy rotor coasts when it is off
    v=np.zeros(len(t)//100+1);x=0
    for i in range(len(v)):
        s=i*100/SR;on=any(a<=s<b for a,b in power);x+=(1-x)*(100/SR)/1.55 if on else -x*(100/SR)/(8.5+6*(1-x));v[i]=x
    return np.interp(np.arange(len(t)),np.arange(len(v))*100,v)
def siren(power,top,seed):
    r=rotor(t,power)*(1+.0035*np.sin(2*np.pi*5.3*t+seed)+.002*np.sin(2*np.pi*.7*t));o=np.zeros(len(t))
    for ports,g in((10,1.),(12,.85)):
        ph=2*np.pi*np.cumsum(r*top*ports/10)/SR
        for n in range(1,15):
            f=r*top*ports/10*n;horn=.25+1/(1+((f-980)/520)**2)+.45/(1+((f-2300)/600)**2);o+=g*np.sin(n*ph+n*n*.7+seed)*horn/n**.72*(f<9000)
    air=sosfilt(butter(2,[500,3200],'band',fs=SR,output='sos'),rng.normal(size=len(t)))*.55;return (o+air*r)*np.clip(r,0,1)**1.7
P=[(0.1,9.5),(14.5,20.5)]
a=siren(P,440,0);b=siren([(x+1.9,y+1.9) for x,y in P],424,2);b=sosfilt(butter(2,1100,fs=SR,output='sos'),b)
n=int(SR*2.8);ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR*2.3);ir=sosfilt(butter(2,[180,2400],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum())
x=a+b*.45;y=x*.8+fftconvolve(x,ir)[:len(x)]*.55
for d,g in((.31,.22),(.74,.14)):k=int(d*SR);y[k:]+=x[:-k]*g
y=np.tanh(y/np.abs(y).max()*1.7);y*=np.clip((D-t)/9,0,1)*np.clip(t/.05,0,1);y=y/np.abs(y).max()*.89
w=wave.open('/tmp/siren.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/siren.wav','-c:a','libmp3lame','-b:a','96k','/home/claude/elasticlines/island/siren.mp3'],check=True)
