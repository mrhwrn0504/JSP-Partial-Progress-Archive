#!/usr/bin/env python3
"""Round 32: fully exact 38D radial vs angular variational separation.

Uses the original source-safe fragment cap and source grid role0/1/2/3,
and the Poisson mass marginal dt for t <= CAPMIN*h. No floating point
or external files/dependencies in *certification*.

python twin32_exact_angular_separation.py --check      # expected exit 0
python twin32_exact_angular_separation.py --negative   # expected exit 2

Scope: natural k=38 cap-signed physical variational model, within one
fixed coordinate multiplier and 512-cell source-safe test support;
NOT all 38D functions, NOT proof of DHL[38,2], source losses missing.
"""
import argparse,sys,math,base64,zlib,time
from fractions import Fraction as F

K=38; N=512; FINE=393216; QSTEP=FINE//N
R=F(1379373467,1312494500)
RHO=F(2624989,10000000)
LAM=F(6308693370963335,576460752303423488)
KAP=F(46653544162031,500000000000000000)
THETA=KAP*(1/LAM-1)*F(1097,500)
CAPMIN=140306; ROOTMAX=393176
BMAX=355048; EMAX=359897; CMAX=371672
M=CAPMIN//QSTEP-1
L=(ROOTMAX+K)//QSTEP-K
FAC=RHO*R*F(K,N)
W_DEN=LAM.denominator*QSTEP**(K-1)
PSI=[max(1,8192*N//(N+120*j+60)) for j in range(M+1)]
ROOT_W=[v*v for v in PSI]
# The following is a zlib/Base85 compression of 474 positive integer values.
# Compression changes only distribution size, never certificate arithmetic.
RADIAL_SUPERVECTOR='c-k%4S#s?-3<J;&=|l6d|BdCqH~qRQjBHCBKoH8TqrbaPnXSIYWZXUOvC{WEr;Reloc*;`{FrY&E358vmz8zjxviJE&v@(1GLIMfs%73hT&>JEhPQ87wfB8bEvq?c)K^xo_H3K+PCK=gHC}7?tg`0a^V(;vJL(x$_N{NvUe>v_?aR2g?zesZZeP2uvg=)Zu4T7ZhrP<~Z+AYGJ?mJnduO#iYW2?UeOBS{eY_#SeJ2OcE_Q8w-BnIK$DX5{_U724IHQf$-YaL0G3MLltR)}!lq1Z3k4LwT+IV<ge?4*Cx=vklmHVZ)y>dr8eGiZ3d^w|BksjZd>o8k;bk|<P>G!=g6r{X1*5P=ut;FwHo&>Hs7;A4EFcgg+jJtc%SX!;E->#NT=2T`>)@Zg@yH=;-u~{5S;H=}!*YfRKb-i{<YhT?Q?x(cG!`2k=zUkYxTU~v}I_EtZWdT5&*`>Gcr&6~LWp4`8iqxHW(D$0PoxFF&2}z}mxZ0*&Mz3`QWo-;0!AwaS#tkUjIC}tO)*jTzS;>(J*B8L+UlY-E#9GP0{ID7i=CjtTr^}n;<}``Ejbp5}=BwXRXGm|JzB8Np7UAlf84o~91f2(ai+%1qy#odh57b@3vdih`)t+peR4hgFI_RG&FXt^W9yx`PJ5TC%rw@C#-`#xQ-_wLGhSI)<-I@hlj^+Zm_5oMnSSqS7X6aR}$A$Q=1)MVuYx_Vuv+mNpv06A_e%9D45wmvcc4FOhM;)aL;dD*Tn!2^-j1K!~!+RYXoPCQ|1PY%ldF)lwbk$OtShL!A>D4|{;Qe?dbvmiXx_5M~QhLI+u{HfORoWMrMho{=`WD*i`cg0XrN`%_+xOnvulZlb`_U!+RlA(k*6ul113~%bi^PjwS7;k)+{w^A1F&GoXEPA9%Nxs6xW_6-K;60TU2QLGL(_9{Y?iEr(O9yft7{n`g1(%FY2HMLp0?NH!YrfXOgOqMFwp&3)9rWbnKAl@XKNgoYPndicidnX#Gt)+I^+-6KBqx8-VvqjIHcw@B^9o0AVM7LoFc>#SDb-8bnP7lmQbA%vIZz23D%LcC(jxY{PY?t{hNLpiUq{DkW;mZ*xHYeb}Vdmtrn24-4Vuw0n%4U%HTmE(p$n02VccPoYG~A03aOiSYWEBJQdIvipeC?wzd{-UQlUBRkaofYg+lv2<7dCndj<*Conn1qfB|aB?_q<c`AT>;;Afd+;3-O3{5rGQjH*Do@XefQ|3)R3`!POnBOdXdP3`4dx49-XUV7J3{#NjKp5+24&-DYY5)*5(wb98Vna)9O=q*b_2GGi9T%jUlN}&U7nZ<epCxkNWQuxSS+n!JnT@)3ErZKelXb$ds;{zgntH7CJ3etnNW+`f4qnsTD-*Yawhk4K(kUhj*(DUyx27q2<}e;kL0L~5dcjDB#lWm2pFNc@oec)ainT*jnZ4n4GpV!ijKMltmzY3`#rJ4YbFuWk9?3)xHZUlQ=t%ty_p0`C&QgCu;j)O1FXM<o;Po2t;P*{C!(R?GvHgx=G|({XQ4KtcBGBf*$|7jg$bLd27j7&@Dp%5LymcD7kA{JgG(=o(B?FnyCo%#^pu}2F%cob#fUp{^bHEwmW%3w88HyChFoJN>CpZj~nJ-K*tfco(Cc&W}qC$3<GL{(ydQRKnk7V)$&zyJe3HJ{jMd&oeR1aVEdeY}dyo3}+#|jzL@da%AR|R`GSC!})rP2h%N=-jT5M3~EuGn-zvpFsyQK~KJFPeu3ek&IR2px}OdSgwmMGehhYqGScF=&?&aXI8APT@05c!SqZN6>~kNo`oT3wENQ<kGU!cAVMqK!EF}MmL)E9r}g98Xpo^W*Z6Ov`ho3;U7Y=9ga})8));&qIY$Q>5Eogz6iBHBavn5cU)N1>JY0KB<0bA(PMSzy%vk`>6u$v&BO#a7H-IdVR1!K?9wwzmYzX_;a1+`ys0hK4SNvQq;CPfk;IXMBNI*@SS#nrpE++K)hEVw#}mFK?{RxP6=J1dd^>mg{lvN{biN?g_sW!fE1vGeu_kY}?s*}O$kp<`)WR=|7O`Y!I5aQgbABLMPpR$^Vq>8XeC4zq=^HH!zZD<DfuR{T&KZPu(*ar2-ezXjO!(-B@+F+C;h!9nQ@Zg1rBU``wNHKV57J(UpaiV+1kQfQ1&N$bAk)5z!-6;t<O}!;0kJStid|mHs)JfA$M~KVbq0*(qq<yeSOmk%jpRx6F?nY!Ijg1`4Zqrl*!QWl^haL)^c*XKLMz9T<je{~Ba>l$*77A*VFmEtE<S{a?5rtKVa|Q&yOUjHrsu};f-mCcd+!C5FE@h!|9*=P2tO;guiwXt(!RA%UjGj1RQ+cec_{GbjP_YS2Th;Pa;e&1I^_1`V)b$-!7y<@<LXN}#N>AKS-jg{z)B61NgK)pt*p5Tj0jJOR+^R)rhjTAywHr$8NeVbSC5>gg!ETDxS3|WU>RciwWj<E^8xinp}y~1#RT5~LF3!z1D0Uh`oM;YUO;rR3l9Uz46(#<l9d)u>G=AI8fW8U9P_~)HPpb}3HZ~_I~ublUNeyZPchv#y*0k(GO0)4ZlXs><Y~*Cu4&sB-VK?|4?6E_WlFDwE@TG*CJtgeG<!n`uC68mD>aA=`ckTwcgQ4nIMn}4_V$S%^h4U!R5}7)vwt+D^G1Abfm$wvFZc4DJATM6dZUK`TLx-~l3X(za(gB9R@x`Gvw&iRT62#Neam?I9DU<vi@SX{VDz^`--qx>wKQ)e7YTo(fpd8e^`BG=Rby&dhd<BWr|7-`5;}GUmFvbx=H_DTxvCmNVHz1n{4)i1Mk+6V_q(v4mbN`#2mA&hWdXXm;6tvKG2~AKmU0=fTF*=|PPIgYt09`UoFRl0=<Zx{9ALVqQ_unu0H^ZZ8}pYFQby+UmyZ19B7{zeg={f>-qT@XjsTQY6_J;Ob@Eq=5(Z7cgcw$EliCr5sM}48u!DhIfk$LyAQ5>;WGc2!S^1lWVQ0<Tp$>wV;~MSzV~)m*=4QFIyE=}@VPuV4iDhW;+xi11^R*8'
ANGULAR_COEFF=[1000000000000,28531915516,-92034362,-2902,12852975]


def packed_moments(dim,marked=False):
    """Exact coefficients of P^dim, P2*P^{dim-1}, (P2)^2 etc.

    For marker P2=sum j_i^2, E[P2^2] uses same/other coordinate terms.
    Kronecker base is rigorously too large for coefficient carries.
    """
    total=sum(ROOT_W)
    worst=total**dim*(1+dim*M*M)**2
    bit=max(64,worst.bit_length()+16)
    assert worst<(1<<bit)
    mask=(1<<bit)-1; modulus=1<<(bit*(L+1))
    def pack(a):return sum(v<<(i*bit) for i,v in enumerate(a) if v)
    def unpack(z):
        out=[]
        for j in range(L+1):out.append(z&mask);z>>=bit
        assert not z
        return out
    P=pack(ROOT_W)
    zero=unpack(pow(P,dim,modulus))
    if not marked:return (zero,)
    p1=pow(P,dim-1,modulus)
    p2=pow(P,dim-2,modulus)
    Q2=pack([w*j*j for j,w in enumerate(ROOT_W)])
    Q4=pack([w*j**4 for j,w in enumerate(ROOT_W)])
    first=unpack(dim*p1*Q2%modulus)
    second=unpack((dim*p1*Q4+dim*(dim-1)*p2*Q2*Q2)%modulus)
    return zero,first,second


def cdf_fine(d,q,s):
    if s<0:return 0
    if s>=d*(q-1):return q**d
    return sum((-1)**j*math.comb(d,j)*math.comb(s-q*j+d,d)
               for j in range(min(d,s//q)+1))


def face_weights():
    W=[];WL=[]
    total=QSTEP**(K-1)
    for v in range(L+1):
        cbase=cdf_fine(K-1,QSTEP,BMAX-QSTEP*v)
        cenl=cdf_fine(K-1,QSTEP,EMAX-QSTEP*v)
        csub=cdf_fine(K-1,QSTEP,CMAX-QSTEP*v)
        w=LAM.numerator*cbase+(LAM.denominator-LAM.numerator)*cenl
        W.append(w)
        WL.append(w*THETA.denominator-THETA.numerator*LAM.denominator*(total-csub))
    return W,WL


def radial_supervector():
    raw=zlib.decompress(base64.b85decode(RADIAL_SUPERVECTOR)).decode('ascii')
    f=[int(x) for x in raw.split(',')]
    assert len(f)==L+1 and min(f)>0
    return f


def scalar_lower_radial(f,C38,C37,WL):
    H=[sum(PSI[u]*f[v+u] for u in range(min(M,L-v)+1))
       for v in range(L+1)]
    I=sum(C38[s]*f[s]*f[s] for s in range(L+1))
    J=sum(C37[v]*WL[v]*H[v]*H[v] for v in range(L+1))
    return FAC*F(J,W_DEN*THETA.denominator*I)


def radial_upper_schur(f,C38,C37,W,cut):
    assert C38 and min(C38)>0 and min(f)>0
    H=[sum(PSI[u]*f[v+u] for u in range(min(M,L-v)+1))
       for v in range(L+1)]
    maxratio=F(0); failed=[]
    for s in range(L+1):
        num=sum(C37[v]*W[v]*PSI[s-v]*H[v]
                for v in range(max(0,s-M),s+1) if W[v])
        rat=FAC*F(num,W_DEN*C38[s]*f[s])
        if rat>maxratio:maxratio=rat
        if rat>=cut:failed.append(s)
    return len(failed)==0,maxratio,failed


def angular_lower_five(C38,C37,WL):
    C38_0,C38_1,C38_2=C38
    C37_0,C37_1,C37_2=C37
    a0,a1,a2,b2,b0=ANGULAR_COEFF
    def radial(t):return a0+a1*(L-t)+a2*(L-t)**2
    def angular(t):return b0+b2*(L-t)**2
    rv=[radial(s) for s in range(L+1)]
    av=[angular(s) for s in range(L+1)]
    I=sum(C38_0[s]*rv[s]*rv[s]
           +2*C38_1[s]*rv[s]*av[s]
           +C38_2[s]*av[s]*av[s] for s in range(L+1))
    assert I>0
    J=0
    for v in range(L+1):
        H0=sum(PSI[u]*(rv[v+u]+u*u*av[v+u])
               for u in range(min(M,L-v)+1))
        H1=sum(PSI[u]*av[v+u] for u in range(min(M,L-v)+1))
        moment=C37_0[v]*H0*H0+2*C37_1[v]*H0*H1+C37_2[v]*H1*H1
        J+=WL[v]*moment
    return FAC*F(J,W_DEN*THETA.denominator*I)


def check(negative=False):
    t=time.monotonic()
    assert QSTEP==768 and M==181 and L==473
    assert (M+1)*QSTEP<=CAPMIN
    assert QSTEP*(L+K)<=ROOTMAX+K
    W,WL=face_weights()
    C38=packed_moments(K,True)
    C37=packed_moments(K-1,True)
    f=radial_supervector()
    rlo=scalar_lower_radial(f,C38[0],C37[0],WL)
    r_ok,rmax,failed=radial_upper_schur(f,C38[0],C37[0],W,F(95316,100000))
    alo=angular_lower_five(C38,C37,WL)
    assert F(95314,100000)<rlo
    assert r_ok and rmax<F(95316,100000)
    assert alo>F(95336,100000)
    assert alo>rmax
    print('FIXED SOURCE-SAFE 38D SPACE:',L+1,'radial coefficients, same PSI')
    print('radial optimum Q_signed >',format(float(rlo),'.14f'))
    print('radial optimum Q_signed <',format(float(F(95316,100000)),'.5f'))
    print('radial Schur max component =',format(float(rmax),'.14f'))
    print('5-term angular Q_signed >',format(float(alo),'.14f'))
    print('RIGOROUS ANGULAR IMPROVEMENT > 0.00020')
    if negative:
        bad1,_,_ = radial_upper_schur(f,C38[0],C37[0],W,F(95310,100000))
        bad2 = alo>F(95337,100000)
        assert not bad1 and not bad2
        print('EXPECTED FAILURE: false radial/angle thresholds rejected')
        return 2
    print('EXACT INTEGER + RATIONAL CERTIFICATE PASS, secs',round(time.monotonic()-t,2))
    return 0



def toy():
    """Independent direct k=3 grid enumeration of P2-angular root/face formula."""
    from itertools import product
    d=3; q=3; cap=2; lim=4
    psi=[2,1,3]
    def rf(s):return 17+3*(lim-s)-2*(lim-s)**2
    def af(s):return 5+(lim-s)**2
    features=lambda js:sum(j*j for j in js)
    directI=0
    directJ=F(0)
    for js in product(range(cap+1),repeat=d):
        s=sum(js)
        if s>lim:continue
        amp=math.prod(psi[j] for j in js)*(rf(s)+features(js)*af(s))
        directI+=amp*amp
    for ys in product(range(cap+1),repeat=d-1):
        s=sum(ys)
        hy=math.prod(psi[j] for j in ys)
        marginal=sum(psi[u]*(rf(s+u)+(features(ys)+u*u)*af(s+u))
                     for u in range(min(cap,lim-s)+1))
        for offsets in product(range(q),repeat=d-1):
            r=q*s+sum(offsets)
            w=F(2,5)*(r<=5)+F(3,5)*(r<=8)-F(1,7)*(r>9)
            directJ+=w*(hy*marginal)**2/F(q**(d-1))
    directJ*=d
    # Independent ordinary 1D coefficient convolution (not Kronecker packing).
    def coeff(d,mode):
        vals={(0,0):1}
        for _ in range(d):
            nxt={}
            for (s,p2),weight in vals.items():
                for j in range(cap+1):
                    if s+j>lim:continue
                    key=(s+j,p2+j*j)
                    nxt[key]=nxt.get(key,0)+weight*psi[j]**2
            vals=nxt
        return [sum(w*p2**mode for (s,p2),w in vals.items() if s==t)
                for t in range(lim+1)]
    c3=[coeff(3,i) for i in range(3)]
    c2=[coeff(2,i) for i in range(3)]
    genI=sum(c3[0][s]*rf(s)**2+2*c3[1][s]*rf(s)*af(s)+c3[2][s]*af(s)**2
             for s in range(lim+1))
    genJ=F(0)
    for v in range(lim+1):
        H0=sum(psi[u]*(rf(v+u)+u*u*af(v+u))
               for u in range(min(cap,lim-v)+1))
        H1=sum(psi[u]*af(v+u) for u in range(min(cap,lim-v)+1))
        w=sum(F(2,5)*(q*v+sum(us)<=5)+F(3,5)*(q*v+sum(us)<=8)
              -F(1,7)*(q*v+sum(us)>9)
              for us in product(range(q),repeat=d-1))/q**(d-1)
        genJ+=w*(c2[0][v]*H0**2+2*c2[1][v]*H0*H1+c2[2][v]*H1**2)
    genJ*=d
    assert directI==genI and directJ==genJ
    print('INDEPENDENT 3D ANGULAR + SIGNED FACE GRID AUDIT PASS')
    return 0

def main():
    p=argparse.ArgumentParser()
    modes=p.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check',action='store_true')
    modes.add_argument('--negative',action='store_true')
    modes.add_argument('--toy',action='store_true')
    x=p.parse_args()
    return toy() if x.toy else check(x.negative)
if __name__=='__main__':sys.exit(main())
