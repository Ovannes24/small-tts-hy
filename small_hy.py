# small-tts-hy | Eastern Armenian | Python 3.9+ | Inspired by rockyfellr/small-tts
# Trained from scratch on synthetic audio, not on the Russian or English weights.
# Source voice & credits: https://huggingface.co/rhasspy/piper-voices/tree/main/hy/hy_AM/gor/medium
import sys,re,wave,base64,zlib,array
from math import tanh,sin,pi,log2
V='aeiouE'
P=' '+V+'IpbtdkgPTKfvszxhmnlrRjSZGcwDCWQ'
N=len(P)
letters=dict(zip('աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփքօֆ','abgdezeETZilxckhDGCmjnSoWpQRsvtrwvPKof'))
digits='զրո մեկ երկու երեք չորս հինգ վեց յոթ ութ ինը'.split()
exc={'եմ':'em','է':'e','ենք':'enK','են':'en','եք':'eK','ով':'ov','ովքեր':'ovKeR','ովքերից':'ovKeriw','ու':'u','և':'jev','ես':'jes','զրո':'zEro','զանգ':'zang','սիրում':'sirum','սիրելի':'sireli','ինը':'inE','հինգ':'hing','միայն':'miaIn','երկու':'jeRku','երեք':'jereK','չորս':'WoRs','ութ':'uT','յոթ':'joT','վեց':'vew','չէ':'We','շնորհակալություն':'SEnoRhakaluTjun','գրել':'gErel','գիրք':'giRK','գրքեր':'gErKeR','սիրտ':'siRt','մարդ':'maRT','գյումրի':'gjumri','ջերմ':'QerEm','բարձր':'baRwEr','թռչուն':'TERWun','փոքր':'PoKEr','գնալ':'gEnal','գնացի':'gEnawi','երևան':'jerevan','սարգսյան':'saRKsjan','խնդրում':'xEndrum','դպրոց':'dEprow','կարդալ':'kaRTal','լսել':'lEsel','ձեզ':'Dez','գիտեմ':'gitem','լավ':'lav','հայերեն':'haIeren','տեղ':'teG','հիմա':'hima','ուստի':'usti','մտածել':'mEtacel','հայաստան':'haIastan','բարև':'barev','հովհաննես':'hovhannes','արև':'arev','արևը':'arevE'}
weak='ես դու նա նրանք մի որ հետ այս այն կամ ու և եվ իմ մեր քո դա ենք եք են'.split()

def word(w,aux=False):
 w=w.replace('եւ','և');a=exc.get(w,'')
 if w=='ես' and aux:a='es'
 if not a:
  if w.startswith('ե'):a='j'
  if w[0]=='ո' and not w.startswith('ու'):a='v'
  if w[0] in 'սզշ' and w[1:2] and w[1] in 'բգթկպտք':a='E'
  i=0
  while i<len(w):
   x=w[i];pair=w[i:i+2];u=letters.get(x,'')
   if pair=='ու':u='u';i+=1
   elif pair=='այ':u='aI';i+=1
   elif x=='և':u='ev' if i else 'jev'
   elif x=='ր' and (i+1==len(w) or w[i+1] not in 'աեէըիոօև'):u='R'
   if i==len(w)-1 and x in 'նմր' and a and a[-1] not in V+'Ij':a+='E'
   a+=u;i+=1
  if len(a)==1 and a not in V:a+='E'
 st=[0]*len(a);vs=[i for i,x in enumerate(a) if x in 'aeiou']
 if vs:
  st[vs[-1]]=0 if w in weak and not aux else 1
  for i in vs[-3::-2]:st[i]=.45
 return a,st

def parse(text):
 c=' ';s=[0];q=False;prev=''
 for w in re.findall('[ա-և՞՛՜]+|[0-9]|[։՝.!?,;:…—\\n]+',text.lower())+['.']:
  if w[0].isdigit():w=digits[int(w)]
  if w[0] in '։՝.!?,;:…—\n':
   if len(c)>1:yield c+' ',s+[0],'?' if q or '?' in w else ',' if w[0] in '՝,;—' else '.'
   c=' ';s=[0];q=False;prev='';continue
  q|='՞' in w;w=re.sub('[՞՛՜]','',w)
  if not w:continue
  a,b=word(w,prev.endswith(('ում','ել','ալ','ած')) or prev in ['ինչպես','լավ','ով','ուր','որտեղ','ինչու','ինչ','դու'])
  if not a:continue
  if len(c)>1:c+=' ';s.append(0)
  c+=a;s+=b;prev=w

mean = [-4.69, -4.43, -4.5, -5.14, -6.28, -6.99, -7.44, -7.48, -7.55, -7.65, -7.67, -7.89, -8.13, -8.36, -8.61, -8.85, -8.94, -8.89, -8.79, -8.54, -8.22, -8.13, -8.4, -8.81, -9.02, -9.08, -9.04, -8.88, -8.95, -9.32, -9.24, -9.17, -9.4, -9.68, -9.86, -10.11, -10.12, -10.13, -10.39]
raw=iter(array.array("b",zlib.decompress(base64.b85decode(b'c-l3)SFmK+bsc!z^)7urZ|lACRc+B|0}vEQLNt&BiDn{(MnNh<UyAusOvHThU;i^d^D(1|kzz(P00}f2APgJreV2b#^}I=+H?P0<IGwDfGOAvsIro^o*Is+Am$wq+LQVU!>L4ABfGCZKSC*dmEbz}3BlO?;A8S<%Q%o|QV6l$Li?L`Fddo3PtB{3Wce&uQdE}Hjsj3TcjXg)pco=GlR`MaO#XSO1X`|RIQjNKUTTUN%E3wIitEC#O)zL{eX96;QmR1Bd4U#t~I+~?LnT}9C%Ug72Y(_)BA{Z_@hD9h`#-c<QYGTVMV1CCe2pLsPqd<@~5R(9AI;TYyhHW$(r<!c%kXUwo#jF`EC^wunZ)~zoo~JN&Ewi*{aSFIsU089nW;Q0s?9(%Ok-(6Nat0}=MYgq~FBeE_35#Rc(W`M0GA)6A!?z`#<ynMVY=FiQ=9_fpC*{TXDQlS=#%YDY?x4&Aw1qTa=^n~S-J%*4IWB?JEGo<>V-g}3>zpkKoSHJ9Wo4eQ2*|WD3khPqDAX3QZJCf`!!~eW0i7C_in`bj1WBoERMN{06xk+=Z7S1zj7=={C^Jw^lcFg#0o&Msf_NYsF@qwbbR?>TuOn)NNU~OK6VxQiwN8KLrW&ZvxM(wvHYW}Wd<U9c_b8l3l(s^@fhx2}@gU|M9u+KMQ;P>yofA!GBsRlp!h|b%C6F;&wJKQ|s18hTGMt!I$zvN7C2+=M)<}rPGc+b=K(E=Jzr~03naK&WBmizIursk)XhALn%^fKP<C<U-qa-mz3z}vEQ<FBI$%0S2EZp!QAXA;#5{Yh+R4K&Nj0MUHp<oJaT472vEiYT*5L7MRDu%ek8PY)!0e%trZpCEiQ;P=NR}sdG=s__}b-iejxbp2_s%M!qYWi_LF{WOB3L_)Ucw^#drEL%s=MxQ8vqH-^CLzlt&-2540A+yA3Ij>$$-)S0rf=w41rOVBEOMvFGmlV~<bJb(5*)S5rk*1<gmh+?%>cnTN~DVzWH2d9cXOJ`<4ly0KucqSJKQ*qt&U_Mh&_Nz1_l%-0g*LICS{YAVl*?E*8u%2DahHBMS>p#Uy~qmDw>r<(+(D`qPoyqscmPpvWi^4u)DBM0Okap%kzxPq<})FOdex1LVXWtU`&Srds@Vtjbl<ztAx?Sq!`;qUSf`|R3)bjfet~KGC$8vp@{?t!y}T%LYF$pHC9r8l2OZmrBP)nJb^=N7eze8F$`&t8-z@qN}r7CO|XlwXk}&9OiBwd!zha^w)%O+(9^qPz?S4v73P96y#_?*$n{T_i7Ro(U@f-Z(i^c3*@dbhXx81~>4IO^kg1kqhOnkHP=lti2)Hx~SvD#nvbrqV+||p<g@CmJ%rqAiSrC%KYI1hw5Rcgrq4lD$U^Z>*<M3=?9S_oo1Dd83frShQPG-(@*yv^^0Kh)ct-(Gpp<5t>b(|D5+a@!BS>-OAA(q3EU{w{ekrIgz1BIR&Fv1uZIW@<e!7^R7A*9qSSRpjKt_#e8K8?dZRQQoRW%{Oppl{S-Neduq7WBrUNSFOkppM;oWM*cR(+R=pFc%F$Au@3N%#I7)9-tZR0bO@=vgR{~>*FacOH<NOJ8>G|pl(p}sfGPipMaWwRLm~K%5DFGS4QS&BMVX6u1Z}9Bz;>X28pATYxoG}QI%fQq@X52rsc<ttTglhRUEmA(^2JXB?eQ6<&lZY+Hoo=fw-ukZG@B*v&e@DjVX5Z41&^th*mPv*G8d6WF{SmxIXbnh4g+oZzxGAP?w1dZjK-6eDWyKXifxUuAcIyK1_&N4y{NG8vQn;NG}Yja4|KR2{Nnzmxm_X=DOCmY+;g8CIV5bU{Rae+$=iv#7D@#5op&r(@Q;7jcS^OPx#<z)6Ujy*!N^QEO6kJ=8&#%MT97Z%L!(E2pW0YXcif**9|`&j*DhPQFAb=3y~rq>axsg{+N&?!idMr;*}Y?%<l>#Fo28%LAnhpPE5zOb&@E4W(7*Es%?l2Q$t6fh(RH_!2K<%8X+j1l9F*|Yq?dpC0P!+tizFT+}v`cQ!&z+*$b&&N~T+<dE^0L`9^7a+z?nYGuOnhO(mrz)lnGefN)*nqR0^QJ6!Rv2bo9$!<glhbaGa<>uuDW6)n|X5Fw>Dt;2rD%4D+GKyKPHWt{~KPeae3wp-0I%L!DbjfqI8E_>0`wt?XyObk|VpD-u)xY&}yXzLb1Dt)G!HLpr4G{aF;cx=E9)Wg6DD%J;JT3}W)N#9gEHk%b^98_4efv~H##lU#rKv@z(cv=Cdc0L|jw$Ahk#tctJyh@}^Yi2y2j3SuWK?T&YjNGkO>V@l-Zh1ngM(&_e5f?W#hxbR`iZ_MSB9P{sgRuo8yNQv^@=P^lkU@!RpaX;gP6J>xuz*ow!Bt>%EVZgP0GKd1&~VNG7P?&nHmDKc6c9Zv42lJW2DyFM=G}BR*LG~jlQrFi$dS{Jjm%XHnr{<cD-)dMm@(A|L^AK?tMI~}>8&a~Dx~x)Uva9Jdt-vLh6RLDGAXpeMn?{^8RlZ%EBY{xXPT(AlH~0Skuh?tM73*%DK5Ooo8j24^MWg&6}HYJU=`5jOsN{XE*U3NMw(3Z{}ggmt27=VGgfC(r_D>NHZ4oeJgE)_Oqxr=X0tISa45CVj@oJ}%sD27FDDXMO!ZRhRCj|)h+&;Wjaxj*bmryMO|)WWNY(X_snjM23(EnXuc)?=uu2?0Dg=QBv#qR_!Q8}Asa0C8BR<p%OHNv@pQl0qIj3I3anz2b-qxTdX%1Bgy_8cMSOS|#rTKbQ#uP$3Q&f=|OkmtVxh|+W7NZW+0;|k8)=gSyqEtkjP35cr2)QD1xam`n=jU+}U1)Abv1XN;CAAU=6M<-El*n6{oPpf65S9i_701qm>1uIChuKWRe3l5Mj`ezJ*Im=hDp~8BfN0bJ#yA2b-G&uo#nc8c@Kn~d2wGWJJA@TBGOeOa3@tiL^mgfq8B)S2#zGn*Iind+%^u}-Fssxv8H#SAO3U=1J8pK}O~YW)&AymwCZgSPxzv4)deCA*X)x7XsEvsqS1vk_5;3TN9sAt#3+z^wI09W9$c_XA$0BDW3n<7`PuJ5@R_fgZW+rT66V8~C*`PE_$g6^#`9>&nKestFDnqEEariK`2RLeES3#pwQsfXoMB5;S?Q4N6#*f%^YWJ81rN-%frKU&$OKQvoHGwmW7dcHeF;x<=NK=;TxGzn^_o#w{YP1E1c20bije<M5v81yK^1{r}qCsn1i<3T0m1Gs;LTbJ=F$wU|#B=!s8nW=Dri)5p9#R!kJt(;+3<D!L?s3<GKy79Uc>)`ns^FQ|63u|vMh|vEXKdM4p_dM{O4u49Dlcl~C3G@v5Wh8vCx~y=S!Pa0Cj@D;j;E@6;I!<9gG>?A=GZEg&eu^v?H~~*?#w`rup7l0F^PpG5V?&30+^}p3zW=t4V}sgP$(#sP-BcT%~3w1&=ieVI-yus9*LV+X<}GHRcay`0VzzWDv%K71LArH(ohCt)tsmmS$3s_wPJ2{1#v8;k1Jozohmz_D9~moH!aVFs`3q2_GqGwa3#5^6parY%%%opH5Yg$#6-WqP*FV_sok5d;yj9Nre}gU8rKv<mOQ5bDmfn`m4%WPxnZbX=-gELxunoi9TLE)mE?jKm7?GZ#GDGimGQ`!T0;Za;;2Z)3|OGlr7Y*Vm6*m%U#>unsRY+}9S9c<9Zlo~E|B_MT8_d<2_mH{98F8}oSXInnkJ;uq+xNA)hzD7m>2?8a8~0~TXd!J2_>o*I>w8I3(R^lar7z!hJl1<(ZtrONHQc5jwH9RS%W~g0+OW}&@5*rmRdALHBn83(3G@5=GYgdG$JabLh6WHBAaM-SqG9CmhN|yOEwdz<7ttbD_Z2ImIn-Ob6g|>Dw0s%P%&?0P+^!nO*3rfj#DJ265GHLpv2Nr<wTUTu4;v*)rs={1uHdX7sjll9)KkZ4Pg*YV5n%&bWocxuApm3ffc!6Y=xmN%1DJn5>E*RP(r9AM5Sjkmq83@L?ywhn<O5fjRYJS6BFBIN=>923<_&uRwvoGC^f@#mHibJY)K{LMuG@g*u(;~Xq7@oWez+Yhl*=iA{YjcS-{OzvjEDV+7hVhEVNYp%SJ>f&8wAVX<-#{rbq?@6KSzED-^D%W*b5&S}Yw$OR(Yq9lB82M->VUsJc<v0vdG?QHESfNF=TlX~k0Y$1qZ}s9p^Xq-=avWd%`fsLV@X(~|qhthn+>u;5t)p==i{wFT2eb0%1tPPskHSQVuJYqO*PKoE;#ks+bwz9xb-sHhcaq|hh!#FN5d0mx#V6;v~jS>ujRZB1|l5i{$$HdhR)g$Ub41!p6nbOnQ0=_AEV>U1jqs=q7yV+gM0Ba`E~bhLCJOF#07B)W7}V@B4gEF;acG0QYHX;}h1&JESc^#Ti|{38X#Lq_UH0i=!v3ra!gH7ZTvh;t31E@TXgh*L|V(#DN~VcW!rSbo8AG&N;pX#hcxsEw<BkZCj5WiTUDnQ<dAr=U_%F6~5l7Oo0h?N!xAlvxvIDK01rJ);T>`c#TK6II3B($VWR;9|&JZEOjuRVJAw2DePcg>-prm@4^0h7?q2u2o7A0VbhSDJBL&C<APo6w1_?Nv&ug2MKP3iesg66HF%-s+o08LB0A*@%pT+&5&KA3~U68#nH6&ILq4(i+o+5YmoYhBHN1YEBZ8qv}zewdy+J*geEoYRI%G34&mXr7iRiQ4zVpp8_KGOit}=+&IYX|UM_+}$wp0RN`@2^Mj%rn5aLYZT(*=>AZf;m2+VLs6&oo5Vn=ByqP*mK?)Y_3w~6AcP%4s#MW!ZKhe$N#8z8BO7I}gs2*f#4hD)dzbKp{wr9w-T*L8@m+*FZ6SJ2YTRL$rNNM1?m01Pv&gg!3)vWzl#Q8CA)91&<864dZGP(o9;P;RFj&Hx~K26U<usB&W}w5b|Z+th<9f|<=KWoeZdVugaBJ=TDaI8^jkv<ju65sW3$f}&CkpcSg}8L5mstDMpRTrX897-I=3kyVXN#8Jwbq*;y}O?QM+B)ZaeN)YJ;Fkg;Dw*)h;k)gm88C4zQsH%h#+bJlOG*$MfQZ8C)9oNo1)GF7hLba2|EFb5Rf`-!TJ`l?Jix_(|2UBGM0i8%Q3JNz9xm4+<2}YF&gK#cvQ(zEPCUnNL017=8sq##;8Y65rM#Q2snDzDSM5JY;Q>7OKPchXX%kpNXR7lerD?4f#l`@d7VGtNu!qj+P=!pR(7M5jbh)y6dL{-m9Wr7{V33q9RN>K9@sS9Jdge5mrb4ElfPeLPcS!R`j5pF}NyqPX9=Bb=@bSBS<q6$>1E{Rl=nrT*t;Dxft3x~ltMpmY5UFHhYFmj__5CSAjSV{|3-Q0`DqGSk_8Z?R=TM=&-#Lk?CSq+rYig{&m;q=Q=<<=yIDRLd2R0&E|Sc=@`I8Npy39`I`gs9F^Z;h%-qgW;xnlo@j7>k+i@<hq|NXc^~X{1nKQcbDHyy-AjmJ?os1aYQ%v8+mzI!eF$n(jjdYz>L5K+K3>2dls<?@}RM)U~9;s&d*4T$zV0WKJDl;A$0@BfnU+?G>z#aZL=23z6kRL*shkfog($pwEQzLbzZc*2>vR9f~k=E2{c<UQX?@Ql7DCX=_C1NVg;_BtaQcGEB@Bi>6WaBZo-9Tw|JQ<OJjdE8J6ccC7T1$dzRE3}wGK7lc&_M2N6@%(BAOamtvf<hpB=rCw>F5?gVq#7S-fO?3zgIfYs^QHP#6NeM;e`hu<|>9{0iVMkoEJynWM9|Ly*Bh<F~OAbmB(ygG`LM4JL6RB%nnULQ|y?&gU2y2CD>Oz@P2`c4)Y=ODbfv)4FA+>Z^t0+;fy@I-DX1?xPj1VdXTawrmscxvIWT6RA>M^&NQc40V16jf<uOc_q49mp4upooBl#0tZj|Egd+Ow3qGc=9mP#7guehLW-2AP-UYHSW`Fm>!CI9B|Gu_~NGno~9-W~u~CDU=kdDJfZ_HmQ8wv~1?P8W$!cc~keouHn?NmcX)6q99D10OOv;mBLpVYr<_q(NKzKq5^YDFnuLoMxGoNTsI8YQY_a-o-UdhG8R1H^_6f+gxVxd+z_djg;l-g42~S3VZVS73+3@tZ8DyEwn_{^-uxQ~)ini*?NV`D2_1mK0_Mb4Jr-iAK#MYEcM=m>v6*K8^>EHv7-$B_ghCpjstjsD#!4RR5Ld9KI-=@|Osj;g3PAWN#D&Q<V9=scGGCRRDi}{;txzT^!-b7w%+MiL=6DKK>rBTp<#hlP%C{<y<8W9_bXh9UYI54FmA*z=C6z54tN3!E=Q2dDh69XvDFmz|q!W)A3&^0Zja;)xxDk|dxr~R>s7|S+$bPIquFN~HW~%YLTICv_j&$1-`mCHZY>gR18jMqoEps0?nBJN(W-!&O=D%v7ie04%)iOFLF!3tDtw8l9)t!{1ag;13L{lS>6w0#UtdW*jb#<gPl&N}9BJva~O;&nfP91usR6dp=D@c|r*;7#^I$RDJc9xivL*g(l&4dVH2@#aD!wgg*C{+b?Py!{_u)QLNz_4jU17d<*cZv;Fg=SC@VBivo&J<fY*L5?E&7>kKfDrIfhb^UYH5MC&R<xDmKkc*%Iuz|}&g+HpS~=DYOoX|RL533DHgzTYQ;;deV@@oB6!$<+#gaH&nLz`!qM1IkmA%B4A+$wBDs{g?>S@7ftXqyQ6P+j*Can?yhb!dGzmQ{IuG%tyI5k;T3hHo9WM!p*F(u6?sl?*Ejuho{lsRF66H!wNkEkZZO%*1Hk)Z{a#?Av0DeCr1ONlEbr)-+37Aq^-D4_Ih<uge<h6d+UhYr#NCd6g}5RholhCs$jXR@MH;$KN!#bBi1$}p(ycBo=M!5z(R!k}Ggi<+0RWFZ@|i_&+LZna%SD9}+d$wD&<o%!!1C%NWTSq8wBxmteZxXrVUJ23|FExR_&aAji9+S5iB<p0fHC2lg2)_)ncZ2PzsJTkRjRn-U?EEY7ty}f>!&&tk@4Gv*oFNkS3WTBVQX$p7)qYt%uirLI<KAeU2IJw-4jElnvwS*QnAz1s*<D)90rfAx((H~u|I`xo|S}{31U6hrC2cRB+o+nURtEQ2;V(RsYvF<Hv4c#BCIoZaWqXM*vo{Rma5_D|1hPY)UTCHC#43`HD4)=TBxE5gF*gx;};b!hse*20dd8df>tVvfMJgxL$6|dXPw%!yIH;Y=9KzLGmbRp-QT@?9f$=7gF6w^VnG0F3w{;!cktwEY+{VOi*Ic}1$)<D^hT9rFg`eGd8-0Bo`>S>@)jLMjQ@0Kb5qgV%rfMp})9#xSfmC0w)Evm8BG7VCE=4yGKEVgo2*h-{}MV54$ZcCF{)yPAUb%(O6G(f)uu17tdvPi^GN3$b1bK$sJ85s^u>K9RLUtTGsPowJ6l*M=bVNEHB!b(WM(quzcoq%YuupZ<K69YR%;RHY^ncb>p&AyE$nK9U?F;~>+;+m#nN>K}iJ$0I;wkhMrlq-vG<h{oDW4hhtjWS=-A+1JSN#<sDvXP{?v&B0s5EYY0tL#BjB&tT6jx6-BAT1sTGd~A`i2auzW}Wg?2YOW@&(UfT8qOH>FDZ}a0^zQuS}Q2{C(oBPf|3o*$;E;xro%~Q+gh@qSE;AjS5{xtsmG42w33n04*I+|<j$H1lza+tdA4ngYh?ySv{26jy(*AoX@}Kl;j8ZZJA2*+u$54rC0Sg$RbezWpl{o#*=Wsd?UY;8EkC`bI&3%)7UvCVz)mvs#m0*CaCNu@#r2&9uqtLVYE~-|0R^{uX_T(0rQBSbwL?r#oy@J|*sh71qh;qC74jg=QbA5)BZ2Lf;z*^ot8ux^_2VZota^!S(ICf>-m5ILmgw9PxxHdI5plGB#~HvB>akMnh)hb6*S*+r`b7Xe)Bk9wMd@U1sXO&_H054fY9_N`+;Z_w?LlpYp{R-;E)+GT1Z{pN&jt3HMypl&RAaL&JHv{8r;sa;AC}T$C7Ol77|#toGL3{%X?d0<)1=BJ(1LJORCQi5DO@pSI-Qh(7uiYv5IQF0&BV2J5f73!pA4L+??~IJ!@^ndijk}k2(4+;x$h;@#LXM2WaF|ta!p~U+sXYFEDhvkhajwf>wfOmBUDBfi0VPjFTN3H8Ja>?ZytS-qpdX6aUO3Y7HP$W9+*okC_`YS5P4Bf(j^}(=^SSz)2pcCyEb#Hi58TqEo_Z&nzdEe2~E-_lK>44eZ%T1=p}3z?Ojrmko|-E(&@5l4OMRVH84^I2t0--`Dhv#J3}f&TaHEx)-r_FR4=7b*dRq!Ul!@WaEQS&bnEn>Y<TW8sq3JZahXXr9f`_fU43fLzvCo%1j(prWnmQyor#%#c4*YsXsX+_xSCx6zEcyR7>$EL7xfyAZtctbP(1Qrzqd}Kr=wCXH67E}xRz+vUAY}+`;UsG9$fGm=}ywpoMOk#i=<N}JM&((>fY1FK(RpY(&k0Pgl8|;#N^zL+FDF4XyWpS942P0axpTwoMd&Ne8^1M-_$STV+^t=HZssqN@aT*rm4%*rmqcPxFR{!`=T=l2UAJ(7N$|C?6b5{U-COPPW1v=#N$a`*=Cu0VWH1*P_mP>CFNuDNd-0J&Q8p1+^cxztdpG3NNTAy>LvE)+zH3A<GF^Wd$6t*x&w-3nkX|^8hA0SrB!x}iJf+?7d9(2+fhPmJTv6w1XkKCwR<6|Ud*+rVFK6fm>sVTW%FaREE9_?;?qdpk>wLZqs;}YH<+DdMc^C^ity~W9vPZJPMX;u8lN^YgIPv1%y<-RZ}c8NF&CVENR7&8;Gkq<EfjE>>;=QhHY_rU0UuqD04NIJCzedgmdu%BcZlViMx&Kf)6iA=S@ROdE~i?VxK!ezJORY7E-Z{Wdz?Bw2TDzxvYL)E6;H>By2D&AZLgLFixm(fpz>_PObLc?s`T~Lvqq*K;;?aEIzW|9AQ>ht%S(Gqho<nN3MK})kS%|}i_&pOIsav#^2O08c8E1~<;X^AuJ*;OnKUP1GccI)fkiS_N_IiF<3vEi#&`{ujQIxCh}(Cpc!?+-XBDmk`NRfDW36ck^7^#BK!})jh&MUw>I1LlJetY0T!3V|j%DOwS#xSx9Om7jXE4B0%UEkvc3v}MF|BS@qgk4nVYKCeyw#h!r92O=xXLraqEqXMRk37fIDSe;@ioN|VbGr}h<a76%#<!02+7u)iBW8IPTy!<5bM~Ag7pcw%5pvo?WG%Mxin|=+F<uxT(ZSSn(|mt^6gYd*eng3=!IAV3jT4sh}YT%_XpG%CMU*f;4&&wu{{#oo9lYZ04Mrx#%jeQmhpb*9A6A&-K4Bu31BTg5(S-=$d%+I1Ig(504dL<!D7<9vLsOG8&4~%E~>in&UCE14Sz_Av?;S>p%OVexmR8ox(;mBd{IJ4kf%H!#f<PepC&vHY3!cO%EtMW+l^*tw%^z<t^=k-efgqWkPkez(XQ1_l1Gg}+3#w~rXKF-30l#Vh+3*0RE_QR9Xl`MS#iar?fS5DbUl9SA5n1u50B^4o7`ylqH(eNaN%KXVK0MC<cYTVou&Jeytg*dE9~zimZqcNovgcT#1{<K>47e+-mHI_+Wmg9nAPn42@JQpcx{X*IPq5dT6Fj21ny}Os5$!eE9MO?G{*f*OHM-39H62hg+<7ca!8`+Wtw}Q^;#acW}b$m%bYkn?=3A6cEOplUe$uTh$jTiCbK(IW!B~Aa0b@%mY+}9VP+lb{vHa!SwT;&nnmgx3$&<7(Oy)vcwR2nk84F!D(gJRqCS`<J|=xI^x~;Q68&sajxH*^J3iHS^7DOE*V4v02`8e=lD4^}PpVmW(??Rx*;vxG?IIB&#=Av;kM(i}`LdC&>lfOHH0~8{{hI*Vg<KO`L1LO0XKL#$vgLHAry>bU#UXVs8uyh5ojyLxmbK9nnN7=spa&*TJ`A!C4@Y~FXK!wlGL&L9^z10^XyfA1;$c*nx^Le+{%qxuC@*GRcoSJWu36s;<+V#6`CR3l(&unDTUx6YBm7ujt7_BPu)awrYcKf2%Z9jT-B=m_d~>1mz_!-XpEn`8HT7rXU7)Dpi^t|W&#gar5`^s(EAX;X*t;{u6K5;mTs!*FVNE*=x0?%Yc;i59I18JfrytZRHPRGUZ^RGcb?2y0Zm<1(Y$X$mznd5_cpF7sZ6AGNZ9nhcecE~mDlfa*%Dn2!Gsm{iqsBt6U#f6RM5EP{-0Pp7hby*u6h|)D39ooo*<<S+!LBn{?h$7yJ-&2i+M(Nuu2$K`TI;W_9O}2M`eS0H%j-{GI|hut^8fLjlcL?W^0g6<Zr(6g_YQlf-%7iW&f;P)T>yTqoUYa?Yq-$92>s(!m$eW;VtKVyk=0#egkXI{_oKKx(2T0A)sOlEsx+SJ5yxOui!E=v1U;kGFaRE|et906vyYW!{k!(9vxS{-(THSlPz-BPd%ba#<KqUMUh1%?%VwLLrdRX@Wd-%zSqUJVe)c%df#-hUXUk3cP=A^X{Il8MBJ?(whs)Q`8}dn1o)sT-^!>J6wMsl7zS}(3d1F@7Z9}_XjLyAy!RXN<?;buF#ziXexJ%i@a?IM%`Qp3%J-Vh(Ctp~-rIPpemzeb=?JmXBdUUf??*5c~*(6`s!=+=TMy4sw%Vym225gCRN$u!Z^((~M;juD3nUXV&wG<E5Je<O9bEoV%r^4gi8^!ItB3g23u;|6>{*&K7Xny-L^cyp~G8XP@0*&_jZ<5h}&1%{ui%09}AwN5Zp#0P%59&R~3<%tB3+toKDezwbw~AXEf%IF$WVm>FY%hoYnmw*y0r$SRyZ$;lJaF#VHcBc3UESEDc5kS+S<<aHP6ZQN=g~sHvQFF8;m%{?<UM_8NP}MA+_4Jl#?mfPkNVd}gW|BjVkaRBjiNo48?m*~b<ttgZuOdlZ)&ut2dA~O`<rnZ4dGfIu6jp}R-KK4g$rzi9cd_rsS%f6TCTMROD7KbGJ3lH(A~J$S`HQ#m^ru{XoI|0vl^aW@@oG;Nz<F%Q^U&)$c&qJs33UHvRXLFEl@RSIs?gp&(1a%e)YmQh5Lh}r%CyI`{;rz*SncddcJu$s<o$E7kP8MzP@m;n=Jye6eMyq+w0U9H`=75ffs4-@j>lqXOQ*e#Z$OTyyEqi_uQD3XYcO5`$St?PNo}a+39WA=5iBc4UL5x4LbfWWI7%69PHR|({DR|#LY6UIP`PF{M;ArZ2j_6mxSdhC3@4Hn)Qv{2EA>8+PasV0+4M~ZRc!O3=J`c5iQ<!WZ<_g(dL-NAT;<jtD0tUtS`f}aer;%b?_rvaSu;gS;`udvn%Jvy=qOK$?4>&TXHydF6ad73y&u}x)g7`Fe<E*Iz5d|*Bxu;PO3G|mQ3UqMQyLXkV~kwn!$-Uw;K$MTfS>poegFaTH1p|bZOoxj#qLoU$w|A&=c;ezO(51`Oi&dl!suYuu@7=dD7YFJ3IB*E*bBRvf~Mqk2xFF)8#}fr+Th&Ul+(kwQQ|h6=H0O?DHif0EhaGKB^uscB@%HdG`u`$!WU-bYqgwatC?f!kF#k`*rMWPk;E~U%V1V=dd`nZ6A4TY&zrDj0PNf3x45Qdf4Fl=7k2MmF!^aele>p^+)cDPVYhvE}*o-&gr1{q-bhpBXwp^trNVkeXvUFKl)+m4$iK*{OtIhYrp=u**%B1{}0-k{i-uj`hS}~VMh=Bi{SY$H}Dtt!cWi5HD_1{yYu_7zUeymMlbD)(L;KF@p0zCn>%*>MqTgi(%9=vPe#Aq*q)w`X8v?p+u#pbxlI>Mx}y@5{Yy&T_~apeNJnopmRn}~WZ2l!UkUzl`GPGP2Y<TQZ|>e7p-{Xp+Y43!)}Exlwzu7JPU}uj|13m}L|KMb(JC{Q0LL7;>*r{VT9fmgVStMWPZq^8A5Mow?8NncI(A07?YfiU2IlpplPn3Fb$;8R)wuqUm>!^Z!JXoXnA}G*eFpMMuT5W!9vL$;thL(UpcU-9ro8GuUi0(YN4sZ2iZo|qew-~1i6=ip#j-oqnX+GH<C;jCxGhdb>@4?N%QqX%1H7LX{M-#Eco<L{7k+$JFNgkE>qdyYVl0^BO9>!Ywq3pD$mP-5%U6rtTXnBt7*1S5w+na2LH(?TFJq(QWG(?<b>^<pY&mmjy&9PL#c2iM^Ju-fwQ#K4;m#|c?Ov+`HrqVbv3**@H7gpV;LO?7%H_j_TC>s6Za!D|Vmw{A^1_w-5jlDC^5&D*{Qq=qD%<tR%9(AvIvR2B-aG745!6;!-v8{o=<<Say76*<YIuefI?59S-GY0Iv#egb4zD6pFThj|ZC^{e@t*8_Qu(xP<RSEqm&2<yvWS>I%ML5Pq^*3CgFD;S!dB_r+jy`q&Fv>Qs<bFx{*|_HCV%H=2cmv*+1L@IB{ZAGY_Wf>`(WX4!cX^l*IT1TuQfi~p8(j3?z6t%?D$4Ok}6wk{EF>wi)v9Gu1@0{J4K@~WN@c$A$!s5UY<RLJJ~^N#W~-y3)}?GD3?3$oo+vRe<?E0V9#g-oy#F@J;!+8`P!BHj{T)LB<o^o`)k^6rfKQv%i)x^qvnp~csMx=jc$r<;jMIuNC`v94M3et6C0UBdG-=1+@sC6F9dCD!^LfkkV~C_8vXOt6=sR1L8|V;iRjzC)KSj0zQ_+@5KtU&IfhG1930WYKe=C?X!hb+Kl{uL@X>{Rz(4C;C?A(@5TsmZtKrc+C>lr2W$9n-ghf7p`BWb^S^%tNxPMqQRyU2VSoBs-X1QgTS-8f@c=OoXHN@$%YgCCjd89G0Bz*r#$FNg3)|z2sDVb(vZyNK9lO&&3vq{hkf?>b6^ohfyS9{DhdsbAww)QB=n-)qgR`~J*_i#mv8k#<y*l>Ej{BEtgdcII=oDZD|9!<)VPIvRM{Xtb<Pc-}}Y8l>P9yD^XGrD*xV-|o7#1mN%yU>i;+E9Fc<wJY=C}TU9i|%Uj5IqK&+zlT^;;0%gMBjKjZ{hVPkMhFaWc&$g8qob<BA(vZog6*JQG;(dkGEm1sZUmIRCUHYYQLnrg*#bdOWzc6YxKm5R-*d#(7R}kH{0Fy?#ghd8ZI7?)U_(3Jv#F%I4G8!6=bG-$JW}`aPeZr+#D~5TRYE@s?Vumtn0>EJBe2|C;Qj=GDR2b``!is=V#?iKkaIW9K53&<??WptQf?d-3v$Qd1#%=`YjWbrrWx<XN*0h(R?@7;v^Y&btwq!@_=^BNp<{`@#(!CPgIF_$uJw7YZO;ysr9#?ci#S!SwzZ*uP#=Xa2G%4JrH}n!O}wr_R%o>t6%S2UG1U$<fq=?z2()5#cQ=+{<%IT;Ld9+^qRlryyP5I??1k{{E30@nc>-g{f*kjHXV;n-m-^3*;zWacNYKQ57si*{Ngv)(5>25=Vfaaz4hSeg%5Rnw|>(9t8X{jJMBIE@TX+@!<&l_adYFxzqSMy+aLV%9shZ2arI@7^nY~p<s0w9_)+uz?5#K2?VH;d^(P-O@uOGjpRn-ePj{KMyYr)ec5C}e>a2ggwRrXc|M_=+5s&W%_t@Ll+MSoz+biLu-+J#`?Bn$8_OH4_e{<&tzj^E0Vh^sr*6H@|*M9unpYOv@n@{lDTMLcnot<4o_uBWq20jfBFTZb3n#;RC{DYfUTSwX2YmK$h)0Llm_q|V=4_bT1yBllmEBW=85c_cP;JW*fO5b}VY;>>w;E!LrRy$0#UbfqVqxBzu@52w<_d18#$E%l@uJ+cx2H{()$JbjQ4)(9T1IG>P+TZ@gH*R;2$Jd^>Y6pYmzxv*L@76yJ&dHZcS5|JF<4w=_!Pdo%jStTDx8IS&dUEB>|K(dRT|Ga&axGYR2p9kJzkK(n<dflralf;@d3$mc?HE71HN1ZLgM+8b?}IoP?fl|De)Gj|o*gakG#8(&FaE#3`{9p^FWw(m_ga@OT`xa)?|F3Zjmedr_a8rQe!yjYy7k`w`ufd(b#UfwciX+!m;U;nfAZ$w(T{ufo%W@jOXBVC-(t~k&vq}pyZ6ZYI1f7Mr91!emEAwO(}S0m>iO?2zxD0AZ=LS{@WlMEdv#|)e*FDS>it%_-Ff%nJ^6XIyqH~k{2#t{>3i>;@!gex{{HGaZ#@3VWdA2e#@n42wgdR^tr}W<j&AB7?A>K|>E>c`d;d>g-ulg-pVG_AKL7o#PhLLxIo*5r*!pGj)l0TK_yw}MExuNM^!Ne2Coi?a+eiQAYnNXB*)ZK*vGm`&eCN5|+vv{6Pn=)YU%%p{C-0<Q!1(&br$<luBfM+(Z=L^}moHy^yBKV(LGO*-&tDq<a`@ppd(L~!uV1g74Bk6)y(HiK{PWWzc7S)t!L9NC{KDnUkM!e>t)g~q>)ls}KmFkSpBy;vwqCo@{y6&8p0$t{+aG*!e8i8@s`lu1_-D^uUHjbGU*DQEmR5f9>e)|!@aen9_CK~?zq<5e{=t{l7Av;z-g$f=_I2C3_rmbcZeQE@f*ftE4(s*y-@ShFv%h+D(ldV6{^s`P-#4FpY+r%-cJJPo5BWoLWIuTI<j-&KZhRgcURnT+dhM@YJ^6>X`?zQQxc%*|t6wbB$Nn}iFI5jd{IdMQcw|0(<Luu(x3%`!(f+m7omIE>H!q#Od7cGl{@=B}edStVF3MVa47bFC4?YV&7f-G8m!p6G{Pyz4kDpw>{Q6C~_V>@7eP2}Mxbe5GU%RzMraK#!d1$WXcR&01<o<LT^smc*fAebR{i8=$Zoc|jcIBrxj{aJN<zf48YOg=Hcrw}9#pKXkj_y4CaPMia>>OXy{@vy4jrY$U?p}TVwdndk+<5Z+xGzsyKk&YBqy0YGZDOnME>~YZ{oui2zv}Ma(Eeica{a^p<ICGuzn)zC(Tzvn@1NP{^*5bwTx<TceNAfC%vy53IQ-!L{xEAjy&?bY#+ElPx6P}s@~eM$^YQolr)%f_PmFKf4Bou<V&B$Ndv*Ks{g3bOjYs~&YuTS}Z#kcgj&ELl{$*?DZ*M&P{@KB$Q|}krw{O>e@!HLYj+t4TUw^pw`NM}%&-nE6<WDbe`JbL1zVON)UfJIH`>pdIoSpbjYwu{k^+Kciy7Q6K4DHo#Jo)_2+5No2dpAda^x{h6vy;8Az5HjFcGiEq()(F9%6pBUd*8X?z9G{O+?CK=+r9VY{o!7YtMeDbfBoue?ZI^K#>Q`5U0wXy&gr|xqdc_!w(}c1_VY&hGj};>w`xxx-o1F7ox`Uu#NT~=)48|*Xlw0{SFUZodwKNB+F@MO{%+|z*X?h-FniBmj>&a&@Ziqf<LM{e&t9V6`PyaUSMNXA+5J6t@ybVQ@lVWrj23><`4_jX=f6`vYOYM0E7jxsci-+!-rjxZCH&hrx8V=odU*4>+XUbKbfJ3FLFZ)Ym%;bGW-fkRkK4`BvRyuUviII_`0&Qt&+Fg2wkiJqU*5lU+t#NqezCxR>Vm^^=|lSuzh+}<%C0|Jr^VgJPu`oJ!E3*I-uQ#d>-4Wb{`i$wi9LStlUDU6qL1>%r^feQ(aQHl)bR(KrGEF}!(WXLU%P$xhV$K>W%l=<+<Em4w-MetaPl8}{J3&IH2>A}CI9=@q34Y*v(~-)cRv~({j;n4&yjClUdi5i_rYslH;BA;Ve?-$(Li@Tw*TlR)qc^wTeIU`qxIm^FW(-Xe(TD~OXTLYrRk6VaqnAicqv&w)4}@<YtpsecmCwLWc}gdXDw@Xxn7T-HiG>>zVd&Suv*(B$+vgi-8_Hz&i`q=c>m@rZ)X4DfB(zhjjZo1XY8Z5o7(^Ln|=JnFC+x&0e|q9P`(3}lid=O^EVz}K(Gb^yhUWBUdj?kxGuqI7s|GrzxDu>0JB91=zRQu13*BYt?3ZY?;T)uATcNscRpDCDU^;QP(&#Lc>cz^y5<TPRqGI-`TSa2LI%?56%3wjD6jx%gSV=>19BiG&^u60U}AR|(x4Rh@^!=wv<G(>(B{`~{jP+^AS9vqYW_>=-8!iFmU#9#wAH&7D9mq`z<>5y&F_JfHv|fxlz7dCVhJKsokpLpKffy}09siHh}8OsP$X)wPS{Ku>T;R>5P;tVHkMKf0HJIt1MW$d6;Q3O9`z9b4)A2#f+-LJ9zY~o$e!P)LgwRZ;XIz3WqvV#jl}7Ffv!ja6CJ2209sRH5YTwb1@k)y<(Do1Bk&j;H-MP${~G}S8K`L|OwM1*@p!&p-LFbuJ=^~$0Q@%apt4we9v_mZoB)=n)#lgB)kOevkb*@9)p!YmDU_R#gH5PDMo4N?ftnJaK*eUh-^*OWB{|cGfZBY#cBak@GMjOgcD2C;1c8!*q~dA?HNZ$EbiwrOw*xT85BSj{0Czxo7tN2Q=JTk8hFmJ7rjDT=sX|>7z&I(tieEegD)9y9YTkML>m?K`5cr9Bh7Z{?=6KUnZ@#_?z$t;Uf+XwB;U*;<E1*7w67#Rd1EQi(0iD$0SMhSx`o1iYHOG(IKZEn@g}E)~=uvBXKtVx6HTu>3MQuKDfg+)H3?YD;gt>~3_fPX{^Q3`1*sOs03|})KUj|tv*)zNdr;yN;%+UV{k0_hZr;B<4pRFG*C=|k{6bkvQ9=dm=0*;CclKdII?n&5@5VrZVdI4PFApu65X>eX2FioK(kZKuL+gJN@6~4N%q{kI#&BuR3t-1`_PC(}M1i(ba*8*9LER}F|y+45RDqL*V!B?+OT~+9im5q6P)qKK}P?wM47(K%e*f^Nu+fbYP3SZg`00!*1#9#5pGzaPls<jJf%;&>{`S}<k|8zZ4>#GlxNq81NXib6i74%E_EZ(Z})L&4r0z8Wkv@0kV6+T1$Red`u3N<kJXfy@e^YPv901$$S@EtG@8@Mq7vI#N|Hsxp@e}7NH>r&GteTFZnr$Al-y8C=SFA){kXny{-t!3(1>QO2n{TdjM9YZau@TXxY{{+U<##j3V?)IF+a$S^Pjqh{-cmzbD*yGvxkvjhwxHsv}Z><LsovHl11+f@|ukhR{k$4L4Wxr!80)|M|bAcA6#&q~qeb)Ep^;&_Psrae=HBBf_q1uf2Dt`NFy#dJdq<l6%Jfl!$=NUAf;n&FK`N_x2`ZIo(=h>X^ya1J7;U`l+=XW*h2+Yq1_zZ$B)OilS!dsju49G@&Hos>_eZG1Pg6ojMreeeS=lxj1WhtwGN^}02se0I!E=q~a=k+xj&+#e~``LJfRmC3*lImSJ=L_(xNTj0TQKI-q&A+ch=|W^zY|bB0%=uv?4MYA@J+{Vkppi0Epat_B>;td_IQ}1e4eWXT)lBRw{)ki-hJdhA|B7G6kLT-gv-%(Ts^<AI8t3^}`05=%d0#zMW%7()YcY@s(6rl9(W-iUp`uuTyrvChV}9Nso!3L-xtsAko=_ete*2%mqSdm&Y)%h<qxSbDxb%Pjp`mD74fw+*l%K<ezflL8Gq&83^Z5p+uL#(h=dX4Tf<Facf8l={&Hp16;(z|11o}()gYRSy6^*O0PgIpPz<&pWUAF5'))))
def matrix(n,m,s):return [[next(raw)*s for _ in range(m)] for _ in range(n)]
A=matrix(161,64,0.03175);B=matrix(48,64,0.019221);C=matrix(40,48,0.006836);D=matrix(121,16,0.013183);Z=matrix(2,16,0.011476)

def dot(x,y):return sum(map(float.__mul__,x,y))
def lin(m,h):return [dot(r,h) for r in m]
def first(w,p,l,r,f,t=None,d=None):
 if t is None:
  a=[w[p],w[l+N],w[r+2*N]]+w[3*N:];x=[1.,.52,.52]+[i*j for i,j in zip(f,[1.,.4,.4,.5,.5,.6,.35])]
 else:
  a=[w[p],w[p+N],w[l+2*N],w[r+3*N]]+w[4*N:]
  x=[1.,t,.35*(1-t)**1.5,.35*(1+t)**1.5]+[i*j for i,j in zip(f,[.6,.23,.23,.4,.4,.15,.3])]+[.55*(t*t-.33),.45*log2(d/13)]
 return [tanh(dot(col,x)) for col in zip(*a)]
def plan(c,st):
 l=len(c);s=st+[0];idx=[P.index(a) for a in c]+[0];out=[]
 for i,a in enumerate(c):
  f=[s[i],s[i-1],s[i+1],max(0,1-i/4),max(0,1-(l-1-i)/5),i/l-.5,1]
  ctx=(idx[i],idx[i-1],idx[i+1],f)
  d,h=lin(Z,first(D,*ctx));d=max(5,min(44,13*2**d))
  out.append((ctx,d,h))
 return out

def frames(text,speed,pitch):
 for c,s,punc in parse(text):
  spans=plan(c,s);t=0;total=sum(d for _,d,_ in spans);h0=0
  for i,(ctx,d,h) in enumerate(spans):
   a=c[i];n=max(3,int(d/speed+.5));next_h=spans[min(i+1,len(c)-1)][2]
   for j in range(n):
    x=(j+.5)/n;z=2*x-1;u=first(A,*ctx,z,d)
    y=lin(C,[tanh(k) for k in lin(B,u)])
    v=min(1,max(0,.5+y[-1]/5))
    sp=[b+2*k for b,k in zip(mean,y)]
    h1=h+.5*abs(z)*((h0 if z<0 else next_h)-h)
    pos=(t+x*d)/total
    hz=115+21*h1+4*sin(t*.04)+7*(.5-pos)+max(0,1-(total-t-x*d)/68)*(61 if punc=='?' else 26 if punc==',' else -3)
    yield pitch*max(81,min(165,hz)),sp,v,a,z,s[i]
   h0=h;t+=d
  for _ in range(7 if punc in ',;:—' else 24):yield 110,None,0,' ',0,0

# 256-point complex transform, two excitation channels packed together
R=range(256);rev=[int(f'{i:08b}'[::-1],2) for i in R]
roots=[[1j**(-2*k/m) for k in range(m)] for m in [1,2,4,8,16,32,64,128]]
win=[sin(pi*i/256) for i in R]
def fft(x):
 y=[x[k] for k in rev]
 for w in roots:
  m=len(w)
  for i in range(0,256,2*m):
   for k,r in enumerate(w,i):
    b=r*y[k+m];y[k+m]=y[k]-b;y[k]+=b
 return y
freq=[*range(0,3501,125),3750,4000,4300,4600,4900,5250,5650,6100,6600,7200,7850,8000]
bins=[]
for j in range(1,129):
 f=j*62.5;i=next(k for k in range(40) if freq[k+1]>=f)
 bins.append((i,(f-freq[i])/(freq[i+1]-freq[i]),1-.70*min(1,(f/5500)**2)))

def shape(sp,v,a,z,s):
 v=min(1,max(0,(v-.21)*1.75))
 # Compress the large fall in level near the end of a phrase.
 level=.5*log2(sum(4**k for k in sp)/39)
 boost=min(1.7,max(-1.25,(-3.35-level)*.53))
 if a in 'ptkfsSxhPTKcwCW':v*=.16
 if a in V+'mnlIj':v=max(.96,v)
 gain=.55 if a in 'ptkbdgPTK' else .24 if a in 'sfSxhcwCW' else -.13 if a==' ' else 0
 pad=[sp[0]]*4+sp+[sp[-1]]*4
 sp=[b+boost+gain+.32*(b-sum(pad[i:i+9])/9)+.36*(i>16) for i,b in enumerate(sp)]
 return [sp[0]-3]+sp+[sp[-1]-2],v

def speak(text,speed=1,pitch=1):
 if not (.4<=speed<=2 and .7<=pitch<=1.6):raise ValueError('speed: 0.4..2, pitch: 0.7..1.6')
 seed=44
 def rand():
  nonlocal seed
  seed=(seed*1664525+1013904223)%4294967296
  return seed/4294967296
 phase=0.;buf=[0j]*256;mix=[0.]*256;out=array.array('h',[0]*1200)
 for hz,sp,v,a,z,s in frames(text,speed,pitch):
  buf=buf[80:]
  for _ in range(80):
   buf.append((rand()-.5)*3.464j);phase+=hz/16000
   if phase>=1:
    phase-=1;dt=phase*16000/hz;b=(16000/hz)**.5*(.92+.16*rand());buf[-1]+=b*(1-dt);buf[-2]+=b*dt
  if sp:
   env,v=shape(sp,v,a,z,s)
   mag=[env[0]]+[env[i]+f*(env[i+1]-env[i]) for i,f,q in bins]
   ce=fft(mag+mag[-2:0:-1]);ce[0]*=.5;ce[128]*=.5
   filt=fft([u.real/128 for u in ce[:129]]+[0]*127)
   e=fft([u*b for u,b in zip(buf,win)]);spec=[0]
   for k,(_,_,q) in enumerate(bins,1):
    p=e[k];r=e[-k].conjugate();q*=v
    spec.append(((p+r)*q**.5-1j*(p-r)*(1-q)**.5)*2**filt[k])
   sig=fft(spec+[u.conjugate() for u in spec[-2:0:-1]])
   for i,w in enumerate(win):mix[i]+=sig[-i].real*w*(80/65536)
  for x in mix[:80]:out.append(round(31500*tanh(1.75*x)))
  mix=mix[80:]+[0.]*80
 if len(out)==1200:raise ValueError('Нужен текст на армянском языке')
 if sys.byteorder=='big':out.byteswap()
 return out.tobytes()

def save(text,path='voice.wav',speed=1,pitch=1):
 pcm=speak(text,speed,pitch)
 with wave.open(str(path),'wb') as f:
  f.setparams((1,2,16000,0,'NONE',''));f.writeframes(pcm)

if __name__=='__main__':
 text=sys.argv[1] if len(sys.argv)>1 else input('Текст: ') if sys.stdin.isatty() else sys.stdin.read()
 path=sys.argv[2] if len(sys.argv)>2 else 'voice.wav'
 save(text,path);print(path)
