"""Independent, astropy/ERFA-free Meeus ch.47 main lunar periodic terms.

Twenty longitude/distance and twenty latitude terms, mean obliquity and
IAU-1976 precession (Meeus ch.21). No nutation, aberration or light time.
Conservative expected angular accuracy 0.05 deg in 1992--2026, sufficient for
a degree-scale flag; not a navigation/occultation ephemeris.
Coefficients are the leading entries of Tables 47.A and 47.B, in 1e-6 deg
and 1e-3 km. The 1992-04-12 worked example provides an absolute sanity gate.
"""
import numpy as np

LR=np.array([
 [0,0,1,0,6288774,-20905355],[2,0,-1,0,1274027,-3699111],
 [2,0,0,0,658314,-2955968],[0,0,2,0,213618,-569925],
 [0,1,0,0,-185116,48888],[0,0,0,2,-114332,-3149],
 [2,0,-2,0,58793,246158],[2,-1,-1,0,57066,-152138],
 [2,0,1,0,53322,-170733],[2,-1,0,0,45758,-204586],
 [0,1,-1,0,-40923,-129620],[1,0,0,0,-34720,108743],
 [0,1,1,0,-30383,104755],[2,0,0,-2,15327,10321],
 [0,0,1,2,-12528,0],[0,0,1,-2,10980,79661],
 [4,0,-1,0,10675,-34782],[0,0,3,0,10034,-23210],
 [4,0,-2,0,8548,-21636],[2,1,-1,0,-7888,24208]],float)
B=np.array([
 [0,0,0,1,5128122],[0,0,1,1,280602],[0,0,1,-1,277693],
 [2,0,0,-1,173237],[2,0,-1,1,55413],[2,0,-1,-1,46271],
 [2,0,0,1,32573],[0,0,2,1,17198],[2,0,1,-1,9266],
 [0,0,2,-1,8822],[2,-1,0,-1,8216],[2,0,-2,-1,4324],
 [2,0,1,1,4200],[2,1,0,-1,-3359],[2,-1,-1,1,2463],
 [2,-1,0,1,2211],[2,-1,-1,-1,2065],[0,1,-1,-1,-1870],
 [4,0,-1,-1,1828],[0,1,0,1,-1794]],float)


def lunar_ecliptic(jd_tt):
    t=(np.asarray(jd_tt)-2451545.)/36525
    lp=218.3164477+481267.88123421*t-.0015786*t*t+t**3/538841-t**4/65194000
    d=297.8501921+445267.1114034*t-.0018819*t*t+t**3/545868-t**4/113065000
    m=357.5291092+35999.0502909*t-.0001536*t*t+t**3/24490000
    mp=134.9633964+477198.8675055*t+.0087414*t*t+t**3/69699-t**4/14712000
    f=93.2720950+483202.0175233*t-.0036539*t*t-t**3/3526000+t**4/863310000
    args=np.radians(np.stack([d,m,mp,f],axis=-1)%360)
    e=1-.002516*t-.0000074*t*t
    al=args@LR[:,:4].T;ab=args@B[:,:4].T
    fac=e[...,None]**np.abs(LR[:,1]);fb=e[...,None]**np.abs(B[:,1])
    a1=np.radians(119.75+131.849*t);a2=np.radians(53.09+479264.290*t);a3=np.radians(313.45+481266.484*t)
    lpr=np.radians(lp);fr=np.radians(f);mpr=np.radians(mp)
    sl=np.sum(LR[:,4]*fac*np.sin(al),axis=-1)+3958*np.sin(a1)+1962*np.sin(lpr-fr)+318*np.sin(a2)
    sb=np.sum(B[:,4]*fb*np.sin(ab),axis=-1)-2235*np.sin(lpr)+382*np.sin(a3)+175*np.sin(a1-fr)+175*np.sin(a1+fr)+127*np.sin(lpr-mpr)-115*np.sin(lpr+mpr)
    radius=385000.56+np.sum(LR[:,5]*fac*np.cos(al),axis=-1)/1000
    return (lp+sl/1e6)%360,sb/1e6,radius


def precess_j2000(vectors,jd_tt):
    t=(np.asarray(jd_tt)-2451545.)/36525
    zeta=np.radians((2306.2181*t+.30188*t*t+.017998*t**3)/3600)
    z=np.radians((2306.2181*t+1.09468*t*t+.018203*t**3)/3600)
    theta=np.radians((2004.3109*t-.42665*t*t-.041833*t**3)/3600)
    x,y,zz=np.moveaxis(np.asarray(vectors),-1,0)
    a=np.sin(zeta)*x+np.cos(zeta)*y
    q=np.cos(zeta)*x-np.sin(zeta)*y
    b=np.cos(theta)*q-np.sin(theta)*zz
    c=np.sin(theta)*q+np.cos(theta)*zz
    return np.stack([np.cos(z)*b-np.sin(z)*a,np.sin(z)*b+np.cos(z)*a,c],axis=-1)


def moon_angles(jd_tt,position_m,ra,dec):
    jd_tt=np.asarray(jd_tt)
    lon,lat,radius=lunar_ecliptic(jd_tt);lon=np.radians(lon);lat=np.radians(lat)
    t=(jd_tt-2451545.)/36525
    eps=np.radians(23+(26+(21.448-46.8150*t-.00059*t*t+.001813*t**3)/60)/60)
    x=radius*np.cos(lat)*np.cos(lon);y=radius*np.cos(lat)*np.sin(lon);z=radius*np.sin(lat)
    moon=np.stack([x,y*np.cos(eps)-z*np.sin(eps),y*np.sin(eps)+z*np.cos(eps)],axis=-1)
    relative=moon-precess_j2000(np.asarray(position_m)/1000,jd_tt)
    relative/=np.linalg.norm(relative,axis=-1)[...,None]
    ra,dec=np.radians([ra,dec]);src=np.array([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
    src=precess_j2000(np.broadcast_to(src,relative.shape),jd_tt)
    # Haversine/atan2 on independently computed RA,Dec; production uses vectors.
    mr=np.arctan2(relative[...,1],relative[...,0]);md=np.arcsin(relative[...,2])
    sr=np.arctan2(src[...,1],src[...,0]);sd=np.arcsin(src[...,2])
    h=np.clip(np.sin((md-sd)/2)**2+np.cos(md)*np.cos(sd)*np.sin((mr-sr)/2)**2,0,1)
    return np.degrees(2*np.arctan2(np.sqrt(h),np.sqrt(1-h)))
