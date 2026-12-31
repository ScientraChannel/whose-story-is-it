"""Calendar drift and winter stars. Standard library only. Dates marked J are Julian (proleptic before 45 BC), G Gregorian.
Year numbers are astronomical: 0 = 1 BC, -499 = 500 BC. Algorithms: Meeus, Astronomical Algorithms (seasons ch.27, dates ch.7, precession ch.21, sun ch.25)."""
from math import *
r=radians; d=degrees
def jd(y,m,D,greg):
    if m<3: y-=1; m+=12
    b=2-floor(y/100)+floor(floor(y/100)/4) if greg else 0
    return floor(365.25*(y+4716))+floor(30.6001*(m+1))+D+b-1524.5
def cal(j,greg):
    z=floor(j+.5); f=j+.5-z; a=z
    if greg:
        k=floor((z-1867216.25)/36524.25); a=z+1+k-floor(k/4)
    b=a+1524; c=floor((b-122.1)/365.25); e=floor(365.25*c); g=floor((b-e)/30.6001)
    D=b-e-floor(30.6001*g); m=g-1 if g<14 else g-13; y=c-4716 if m>2 else c-4715
    return y,m,D
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def s(j,greg=False): y,m,D=cal(j,greg); return f'{M[m-1]} {D}'
def sunlon(j):
    T=(j-2451545)/36525
    L=280.46646+36000.76983*T+.0003032*T*T; m=r(357.52911+35999.05029*T-.0001537*T*T)
    c=(1.914602-.004817*T)*sin(m)+(.019993-.000101*T)*sin(2*m)+.000289*sin(3*m)
    return (L+c)%360
def season(y,target):
    j=jd(y,{0:3,90:6,180:9,270:12}[target],22,True)
    for _ in range(20):
        e=(target-sunlon(j)+180)%360-180; j+=e*365.2422/360
    return j
def obl(T): return 23.439291-.0130042*T
def star(ra,de,pr,pd,j):          # J2000 deg, proper motion arcsec/yr (pr includes cos dec)
    T=(j-2451545)/36525; yr=T*100
    ra+=pr*yr/3600/cos(r(de)); de+=pd*yr/3600
    z1=r((2306.2181*T+.30188*T*T+.017998*T**3)/3600); z2=r((2306.2181*T+1.09468*T*T+.018203*T**3)/3600); t=r((2004.3109*T-.42665*T*T-.041833*T**3)/3600)
    a=r(ra);b=r(de)
    A=cos(b)*sin(a+z1);B=cos(t)*cos(b)*cos(a+z1)-sin(t)*sin(b);C=sin(t)*cos(b)*cos(a+z1)+cos(t)*sin(b)
    return d(atan2(A,B)+z2)%360,d(asin(C))
S={'Mintaka':(83.001667,-.299095,.00064,-.00069),'Alnitak':(85.189694,-1.942574,.00319,.00203),'Sirius':(101.287155,-16.716116,-.54601,-1.22307)}
def sun(j):
    e=r(obl((j-2451545)/36525));l=r(sunlon(j)); return d(atan2(cos(e)*sin(l),cos(l)))%360,d(asin(sin(e)*sin(l)))
def vec(a,b): a,b=r(a),r(b); return cos(b)*cos(a),cos(b)*sin(a),sin(b)
def cr(u,w):
    n=(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]);q=sqrt(sum(x*x for x in n));return tuple(x/q for x in n)
dot=lambda u,w:sum(a*b for a,b in zip(u,w))
def rise_az(lat,de): return d(acos(sin(r(de))/cos(r(lat))))
def ha0(lat,de,h=0): return d(acos((sin(r(h))-sin(r(lat))*sin(r(de)))/(cos(r(lat))*cos(r(de)))))
if __name__=='__main__':
    for y in (1900,2026): assert s(season(y,270),True) in('Dec 21','Dec 22')
    assert jd(1582,10,15,True)-jd(1582,10,4,False)==1
    print('A. Real season dates in the calendar people used (Julian until 1582)')
    for y in (-44,274,325,354,1079,1582): print(f'{y:6d} spring {s(season(y,0))}, winter solstice {s(season(y,270))}  | Gregorian equivalent {s(season(y,0),True)}, {s(season(y,270),True)}')
    print('B. Dec 25 Julian = Gregorian date:',[(y,s(jd(y,12,25,False),True)) for y in (-3,1,274,354,1582,1751,2026)])
    print('   Apr 23 Julian 2026 =',s(jd(2026,4,23,False),True))
    print('C. 365-day Egyptian year: day 2 of the five extra days (birthday of Horus the Elder). Anchor 1 Thoth 747 BC = Feb 26 J')
    epo=jd(-746,2,26,False)
    for y in (-2780,-1500,-1000,-600,-550,-500,-450,-400,-237,-25):
        n=round((jd(y,7,1,False)-epo)/365); j=epo+365*n-4; print(f'{y:6d} birthday {s(j)} J; solstices that year {s(season(y,270))} J')
    c=min(range(-700,-300),key=lambda y:abs(epo+365*round((jd(y,12,25,False)-epo)/365)-4-season(y,270)))
    print('   closest to the solstice in astronomical year',c)
    print('D. 365-day Persian year, 1 Farvardin. Anchor Jun 16 632 J (Yazdegerd III)')
    epo=jd(632,6,16,False)
    for y in (400,500,632,800,900,1000,1006,1079):
        n=round((jd(y,6,1,False)-epo)/365); 
        j=epo+365*n; print(f'{y:6d} Nowruz {s(j)} J; spring equinox {s(season(y,0))} J')
    print('E. 13 Farvardin (Tehran, new year is the day whose noon follows the equinox)')
    print('  ',[(y,s(floor(season(y,0)+3.5/24)+13,True)) for y in range(2020,2032)])
    print('F. Stars and the December sunrise, latitude 31.7 N')
    lat=31.7
    for y in (-2999,-999,-3,354,2026):
        g=y>1582
        jm=min((jd(y,1,1,g)+k for k in range(365)),key=lambda j:abs((star(*S['Sirius'],j)[0]-sun(j)[0])%360-180))
        # belt line, extended past Sirius to the eastern horizon: best match to next sunrise on control nights
        out=[]
        sol=season(y,270)
        for off in (-60,-40,-20,-10,0,4,10,20,40):
            j=sol+off;ra,de=sun(j);az=rise_az(lat,de);dawn=ra-ha0(lat,de)
            m,z,si=(vec(*star(*S[k],j)) for k in('Mintaka','Alnitak','Sirius'));gd=cr(m,si);best=[]
            for q in range(721):
                L=dawn-q/4;E=vec(L+90,0);N=vec(L+180,90-lat);Z=vec(L,lat)
                if min(dot(Z,m),dot(Z,z),dot(Z,si))<0:continue
                p=cr(gd,Z)
                if dot(cr(si,p),gd)<0:p=tuple(-x for x in p)
                b=d(atan2(dot(E,p),dot(N,p)))%360
                if b>180 or dot(si,p)<0:continue
                best.append(abs(b-az))
            out.append(f'{off:+d}d:{min(best):.1f}' if best else f'{off:+d}d:none')
        sj=sol; rs,ds=star(*S['Sirius'],sj); ra,de=sun(sj)
        setlst=ra+ha0(lat,de); riselst=rs-ha0(lat,ds); gap=((riselst-setlst+180)%360-180)/15.041
        dawn=ra-ha0(lat,de); h=(dawn-rs+180)%360-180
        alt=d(asin(sin(r(lat))*sin(r(ds))+cos(r(lat))*cos(r(ds))*cos(r(h))))
        print(f'{y:6d} Sirius highest at midnight {s(jm,g)} ({(jm-sol+182.6)%365.2422-182.6:+.0f} days from solstice); at solstice rises {gap:+.1f} h from sunset at azimuth {rise_az(lat,ds):.0f} (Sun {rise_az(lat,de):.0f}); altitude at sunrise {alt:.0f}')
        print('        miss of belt-Sirius line from sunrise point, best hour, degrees:',' '.join(out))
