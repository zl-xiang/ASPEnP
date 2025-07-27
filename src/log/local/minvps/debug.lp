i(T1,3,T2,3) :- val(T1,3,PRJX2),val(T2,3,PRJX2),not empty(PRJX2),label(T1,_,_,_,_,_),label(T2,_,_,_,_,_).
i(T1,4,T2,4) :- val(T1,4,PRJX2),val(T2,4,PRJX2),not empty(PRJX2),place(T1,_,_,_,_,_,_,_),place(T2,_,_,_,_,_,_,_).
i(T1,3,T2,3) :- val(T1,3,PRJX2),val(T2,3,PRJX2),not empty(PRJX2),artist_credit(T1,_,_,_,_,_),artist_credit(T2,_,_,_,_,_).
i(T1,4,T2,4) :- val(T1,4,PRJX2),val(T2,4,PRJX2),not empty(PRJX2),artist_credit(T1,_,_,_,_,_),artist_credit(T2,_,_,_,_,_).
i(T1,6,T2,6) :- val(T1,6,PRJX2),val(T2,6,PRJX2),not empty(PRJX2),place(T1,_,_,_,_,_,_,_),place(T2,_,_,_,_,_,_,_).
i(TU1,4,TU2,4) :- val(TU1,4,PRJX2),val(TU2,4,PRJX2),not empty(PRJX2),release_group(TU1,_,_,_,_),release_group(TU2,_,_,_,_).
i(T1,11,T2,11) :- val(T1,11,PRJX2),val(T2,11,PRJX2),not empty(PRJX2),artist(T1,_,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,_,_,_,_,_,_,_,_,_,_,_,_,_,_).
i(T2,6,T1,6) :- val(T2,6,PRJX2),val(T1,6,PRJX2),not empty(PRJX2),release(T2,_,_,_,_,_,_,_,_,_,_),release(T1,_,_,_,_,_,_,_,_,_,_).
i(T1,9,T2,9) :- val(T1,9,PRJX2),val(T2,9,PRJX2),not empty(PRJX2),release(T1,_,_,_,_,_,_,_,_,_,_),release(T2,_,_,_,_,_,_,_,_,_,_).
eqo(X,Y,0) :- track(_,X,_,MI,P,_,NA,_,_,_),track(_,Y,_,MI2,P,_,NA1,_,_,_),sim(NA,NA1,S),S>=95,eqo(MI,MI2,_),not empty(P).
eqo(X,Y,0) :- track(_,X,_,_,_,_,NA,ACI,_,_),track(_,Y,_,_,_,_,NA1,ACI2,_,_),sim(NA,NA1,S),S>=95,eqo(ACI,ACI2,_).
eqo(X,Y,0) :- recording(_,X,NA,ACI,L,V),recording(_,Y,NA1,ACI2,L,V),sim(NA,NA1,S),S>=90,eqo(ACI,ACI2,_),not empty(L),not empty(V).
eqo(X,Y,0) :- medium(_,X,REI,P,_,_),medium(_,Y,REI2,P,_,_),eqo(REI,REI2,_),not empty(P).
%!trace_rule{" artist_credit (%,%) are merged since have the same recordings (%,%)", X,Y,RE,RE1}.
eqo(X,Y,0) :- release(_,X,_,_,_,B,_,_,_,_,_),release(_,Y,_,_,_,B,_,_,_,_,_),not empty(B).
%!trace_rule{" artist_credit (%,%) are merged since they have the same release_group (%,%)", X,Y,RG,RG1}.
eqo(X,Y,0) :- release_group(_,X,_,_,_),release_group(_,Y,_,_,_),release(_,REI,X2,_,_,_,_,_,_,_,_),release(_,REI2,Y2,_,_,_,_,_,_,_,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(REI,REI2,_).
%!trace_rule{" artist_credit (%,%) are merged since they have the same release (%,%) from (%,%)", X,Y,REI,REI1,X1,Y1}.
eqo(X,Y,0) :- artist(_,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(_,Y,_,_,_,_,_,_,_,_,_,_,_,_,_),artist_credit_name(_,ACI,P,X2,_),artist_credit_name(_,ACI2,P,Y2,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(ACI,ACI2,_),not empty(P).
%!trace_rule{" artist_credit (%,%) are merged since they have the same track (%,%)", X,Y,TR,TR1}.
eqo(X,Y,0) :- area(_,X,_,_,_),area(_,Y,_,_,_),place(_,PI,_,_,_,X2,_,_),place(_,PI2,_,_,_,Y2,_,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(PI,PI2,_).
eqo(X,Y,0) :- area(_,X,_,_,_),area(_,Y,_,_,_),label(_,LI,_,_,X2,_),label(_,LI2,_,_,Y2,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(LI,LI2,_).
eqo(X,Y,0) :- label(TU1,X,NA,_,ARI,_),label(TU2,Y,NA1,_,ARI2,_),sim(NA,NA1,S),S>=90,val(TU1,3,PRJ4),val(TU2,3,PRJ4),not empty(PRJ4),eqo(ARI,ARI2,_).
eqo(X,Y,0) :- place(_,X,NA,PT,_,ARI,_,_),place(_,Y,NA1,PT,_,ARI2,_,_),not empty(PT),sim(NA,NA1,S),S>=90,not empty(PT),eqo(ARI,ARI2,_).
eqo(X,Y,0) :- track(_,X,_,MI,P,_,_,ACI,_,_),track(_,Y,_,MI2,P,_,_,ACI2,_,_),eqo(MI,MI2,_),not empty(P),eqo(ACI,ACI2,_).
eqo(X,Y,0) :- track(_,X,RI,MI,P,_,_,_,_,_),track(_,Y,RI2,MI2,P,_,_,_,_,_),eqo(RI,RI2,_),eqo(MI,MI2,_),not empty(P).
eqo(X,Y,0) :- artist_credit(_,X,_,_,_,_),artist_credit(_,Y,_,_,_,_),recording(_,RE,_,X2,_,_),recording(_,RE2,_,Y2,_,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(RE,RE2,_).
eqo(X,Y,0) :- artist_credit(_,X,_,_,_,_),artist_credit(_,Y,_,_,_,_),release_group(_,RG,_,X2,_),release_group(_,RG2,_,Y2,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(RG,RG2,_).
eqo(X,Y,0) :- artist_credit(_,X,_,_,_,_),artist_credit(_,Y,_,_,_,_),release(_,REI,_,X2,_,_,_,_,_,_,_),release(_,REI2,_,Y2,_,_,_,_,_,_,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(REI,REI2,_).
eqo(X,Y,0) :- artist_credit(_,X,_,_,_,_),artist_credit(_,Y,_,_,_,_),track(_,TR,_,_,_,_,_,X2,_,_),track(_,TR2,_,_,_,_,_,Y2,_,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(TR,TR2,_).
activeo(X,Y,18) :- artist(_,X,NA,_,_,_,_,_,_,_,_,_,_,ARI,_),artist(_,Y,NA1,_,_,_,_,_,_,_,_,_,_,ARI2,_),sim(NA,NA1,S),S>=95,eqo(ARI,ARI2,_).
activeo(X,Y,19) :- release(TU1,X,RGI,_,NA,_,_,_,_,_,_),release(TU2,Y,RGI2,_,NA1,_,_,_,_,_,_),sim(NA,NA1,S),S>=90,eqo(RGI,RGI2,_),val(TU1,6,PRJ5),val(TU2,6,PRJ5),not empty(PRJ5).
activeo(X,Y,20) :- artist(TU1,X,NA,_,BY,_,_,_,_,_,_,_,_,_,_),artist(TU2,Y,NA1,_,BY,_,_,_,_,_,_,_,_,_,_),sim(NA,NA1,S),S>=90,not empty(BY),val(TU1,11,PRJ5),val(TU2,11,PRJ5),not empty(PRJ5).
activeo(X,Y,21) :- artist_credit(_,X,NA,_,_,_),artist_credit(_,Y,NA1,_,_,_),sim(NA,NA1,S),S>=85,artist_credit_name(_,X2,P,AI,_),artist_credit_name(_,Y2,P,AI2,_),eqo(X,X2,_),eqo(Y,Y2,_),not empty(P),eqo(AI,AI2,_).
activeo(X,Y,22) :- track(_,X,_,_,_,_,NA,_,L,_),track(_,Y,_,_,_,_,NA1,_,L,_),sim(NA,NA1,S),S>=95,not empty(L).
activeo(X,Y,23) :- track(_,X,_,_,P,N,NA,_,L,IDT),track(_,Y,_,_,P,N,NA1,_,L,IDT),sim(NA,NA1,S),S>=85,not empty(P),not empty(N),not empty(L),not empty(IDT).
activeo(X,Y,24) :- recording(_,X,NA,_,L,V),recording(_,Y,NA1,_,L,V),sim(NA,NA1,S),S>=85,not empty(L),not empty(V).
activeo(X,Y,25) :- recording(_,X,NA,ACI,_,V),recording(_,Y,NA1,ACI2,_,V),sim(NA,NA1,S),S>=85,eqo(ACI,ACI2,_),not empty(V).
activeo(X,Y,26) :- recording(_,X,NA,_,_,_),recording(_,Y,NA1,_,_,_),track(_,TI,X2,_,_,_,_,_,_,_),track(_,TI2,Y2,_,_,_,_,_,_,_),sim(NA,NA1,S),S>=85,eqo(X,X2,_),eqo(Y,Y2,_),eqo(TI,TI2,_).
activeo(X,Y,27) :- release(_,X,_,ACI,NA,_,_,_,_,_,_),release(_,Y,_,ACI2,NA1,_,_,_,_,_,_),sim(NA,NA1,S),S>=90,eqo(ACI,ACI2,_).
activeo(X,Y,28) :- release(_,X,RGI,ACI,_,_,_,_,_,_,_),release(_,Y,RGI2,ACI2,_,_,_,_,_,_,_),eqo(RGI,RGI2,_),eqo(ACI,ACI2,_).
activeo(X,Y,29) :- release_group(_,X,NA2,ACI,_),release_group(_,Y,NA3,ACI2,_),sim(NA2,NA3,S),S>=85,eqo(ACI,ACI2,_).
activeo(X,Y,30) :- release_group(TU1,X,NA2,_,_),release_group(TU2,Y,NA3,_,_),sim(NA2,NA3,S),S>=90,val(TU1,4,PRJ4),val(TU2,4,PRJ4),not empty(PRJ4).
activeo(X,Y,31) :- label(TU1,X,NA,_,_,_),label(TU2,Y,NA1,_,_,_),sim(NA,NA1,S),S>=90,val(TU1,3,PRJ4),val(TU2,3,PRJ4),not empty(PRJ4).
activeo(X,Y,32) :- label(_,X,NA,_,_,END),label(_,Y,NA1,_,_,END),sim(NA,NA1,S),S>=90,not empty(END).
activeo(X,Y,33) :- label(_,X,NA,_,ARI,_),label(_,Y,NA1,_,ARI2,_),sim(NA,NA1,S),S>=90,eqo(ARI,ARI2,_).
activeo(X,Y,34) :- place(TU1,X,_,_,_,_,_,_),place(TU2,Y,_,_,_,_,_,_),val(TU1,6,PRJ2),val(TU2,6,PRJ2),not empty(PRJ2).
activeo(X,Y,35) :- place(_,X,NA,_,_,ARI,_,_),place(_,Y,NA1,_,_,ARI2,_,_),sim(NA,NA1,S),S>=90,eqo(ARI,ARI2,_).
activeo(X,Y,36) :- place(_,X,NA,PT,_,_,_,_),place(_,Y,NA1,PT,_,_,_,_),sim(NA,NA1,S),S>=90,not empty(PT).
activeo(X,Y,37) :- place(_,X,NA,_,_,_,_,_),place(_,Y,NA1,_,_,_,_,_),sim(NA,NA1,S),S>=85,sim(ADD14,ADD24,S2),S2>=85,val(place,4,ADD14),val(place,4,ADD24).
activeo(X,Y,38) :- area(_,X,NA,ART,END),area(_,Y,NA1,ART,END),sim(NA,NA1,S),S>=85,not empty(ART),not empty(END).
activeo(X,Y,39) :- area(_,X,_,_,_),area(_,Y,_,_,_),artist(_,AI,_,_,_,_,_,_,_,_,_,_,_,X2,_),artist(_,AI2,_,_,_,_,_,_,_,_,_,_,_,Y2,_),eqo(X,X2,_),eqo(Y,Y2,_),eqo(AI,AI2,_).
activeo(X,Y,40) :- artist(_,X,NA,SN,BY,_,_,_,_,_,_,AT,G,ARI,C),empty(G),empty(C),empty(ARI),empty(BY),empty(AT),artist(_,Y,NA1,SN1,_,_,_,_,_,_,_,_,_,_,_),sim(NA,NA1,S),S>=97,sim(SN,SN1,S1),S1>=97.
eqv(T1,4,T2,4,0) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),sim(ADD2,ADD12,S1),S1>=90,eqo(X,X2,_),val(place,4,ADD2),val(place,4,ADD12).
activev(T1,4,T2,4,42) :- place(T1,X,_,_,_,ARI,_,_),place(T2,X2,_,_,_,ARI2,_,_),eqo(X,X2,_),eqo(ARI,ARI2,_).
activev(T1,4,T2,4,43) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2,_),val(T1,6,PRJ3),val(T2,6,PRJ3),not empty(PRJ3).
activev(T1,4,T2,4,44) :- place(T1,X,_,PT,_,_,_,_),place(T2,X2,_,PT,_,_,_,_),eqo(X,X2,_),not empty(PT).
eqv(T1,3,T2,3,0) :- label(T1,X,_,_,_,_),label(T2,X2,_,_,_,_),sim(LT2,LT12,S2),S2>=95,eqo(X,X2,_),val(label,3,LT2),val(label,3,LT12).
activev(T1,3,T2,3,46) :- label(T1,X,NA,_,_,_),label(T2,X2,NA1,_,_,_),sim(NA,NA1,S),S>=85,eqo(X,X2,_).
activev(T1,3,T2,3,47) :- artist_credit(T1,X,_,_,_,_),artist_credit(T2,X2,_,_,_,_),eqo(X,X2,_).
activev(T1,4,T2,4,48) :- artist_credit(T1,X,_,_,_,_),artist_credit(T2,X2,_,_,_,_),eqo(X,X2,_).
eqv(T1,6,T2,6,0) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2,_),val(T1,4,PRJ3),val(T2,4,PRJ3),not empty(PRJ3).
eqv(T1,6,T2,6,0) :- place(T1,X,NA,PT,_,_,_,_),place(T2,X2,NA1,PT,_,_,_,_),sim(NA,NA1,S),S>=95,eqo(X,X2,_),not empty(PT).
active(T1,6,T2,6,51) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),sim(CD2,CD12,S),S>=90,eqo(X,X2,_),val(place,6,CD2),val(place,6,CD12).
activev(T1,6,T2,6,52) :- place(T1,_,NA,_,_,_,_,_),place(T2,_,NA1,_,_,_,_,_),sim(NA,NA1,S),S>=90,sim(ADD4,ADD14,S2),S2>=90,val(place,4,ADD4),val(place,4,ADD14).
activev(T1,6,T2,6,53) :- place(T1,_,_,_,_,_,_,_),place(T2,_,_,_,_,_,_,_),val(T1,4,PRJ2),val(T2,4,PRJ2),not empty(PRJ2).
activev(T1,6,T2,6,54) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2,_).
activev(TU1,4,TU2,4,55) :- release_group(TU1,X,_,_,_),release_group(TU2,X2,_,_,_),sim(TY2,TY12,S),S>=90,eqo(X,X2,_),val(release_group,4,TY2),val(release_group,4,TY12).
activev(TU1,4,TU2,4,56) :- release_group(TU1,X,_,ACI,_),release_group(TU2,X2,_,ACI2,_),eqo(X,X2,_),eqo(ACI,ACI2,_).
eqv(TU1,11,TU2,11,0) :- artist(TU1,X,NA,_,_,_,_,_,_,_,_,_,_,_,_),artist(TU2,X2,NA1,_,_,_,_,_,_,_,_,_,_,_,_),sim(NA,NA1,S),S>=95,sim(AT4,AT14,S2),S2>=95,eqo(X,X2,_),val(artist,11,AT4),val(artist,11,AT14).
activev(TU1,11,TU2,11,58) :- artist(TU1,X,NA,_,_,_,_,_,_,_,_,_,_,_,_),artist(TU2,X2,NA1,_,_,_,_,_,_,_,_,_,_,_,_),sim(NA,NA1,S),S>=85,sim(AT4,AT14,S2),S2>=85,eqo(X,X2,_),val(artist,11,AT4),val(artist,11,AT14).
activev(TU1,11,TU2,11,59) :- artist(TU1,X,_,SN,_,_,_,_,_,_,_,_,_,_,_),artist(TU2,X2,_,SN1,_,_,_,_,_,_,_,_,_,_,_),sim(SN,SN1,S),S>=85,sim(AT4,AT14,S2),S2>=85,eqo(X,X2,_),val(artist,11,AT4),val(artist,11,AT14).
activev(TU1,11,TU2,11,60) :- artist(TU1,X,_,_,BY,_,_,_,_,_,_,_,_,_,_),artist(TU2,X2,_,_,BY,_,_,_,_,_,_,_,_,_,_),sim(AT2,AT12,S2),S2>=85,eqo(X,X2,_),not empty(BY),val(artist,11,AT2),val(artist,11,AT12).
activev(TU1,11,TU2,11,61) :- artist(TU1,X,_,_,_,_,_,_,_,_,_,_,G,_,_),artist(TU2,X2,_,_,_,_,_,_,_,_,_,_,G,_,_),sim(AT2,AT12,S2),S2>=85,eqo(X,X2,_),not empty(G),val(artist,11,AT2),val(artist,11,AT12).
activev(T1,6,T2,6,62) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),sim(S2,S12,SI),SI>=85,eqo(X,X2,_),val(release,6,S2),val(release,6,S12).
activev(T1,9,T2,9,63) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),sim(S2,S12,SI),SI>=85,eqo(X,X2,_),val(release,6,S2),val(release,6,S12).
 :- release(_,X,_,_,_,B,_,_,_,_,_),release(_,X2,_,_,_,B1,_,_,_,_,_),B!=B1,not empty(B),eqo(X,X2,_).
 :- release(_,X,RGI,_,_,_,_,_,_,_,_),release(_,X2,RGI1,_,_,_,_,_,_,_,_),not eqo(RGI,RGI1,_),eqo(X,X2,_).
 :- release(_,X,_,AC,_,_,_,_,_,_,_),release(_,X2,_,AC1,_,_,_,_,_,_,_),not eqo(AC,AC1,_),not empty(AC),not empty(AC1),eqo(X,X2,_).
 :- recording(_,X,_,ACI,_,_),recording(_,X2,_,ACI1,_,_),not eqo(ACI,ACI1,_),not empty(ACI),not empty(ACI1),eqo(X,X2,_).
 :- track(_,X,_,_,_,_,_,ACI,_,_),track(_,X2,_,_,_,_,_,ACI1,_,_),not eqo(ACI,ACI1,_),not empty(ACI),not empty(ACI1),eqo(X,X2,_).
 :- label(_,X,_,_,ARI,_),label(_,X2,_,_,ARI1,_),not empty(ARI),not empty(ARI1),not eqo(ARI,ARI1,_),eqo(X,X2,_).
 :- release_group(_,X,_,ACI,_),release_group(_,X2,_,ACI1,_),not eqo(ACI,ACI1,_),not empty(ACI),not empty(ACI1),eqo(X,X2,_).
 :- artist_credit_name(_,ACI,P,AI,_),artist_credit_name(_,ACI2,P,AI1,_),not empty(P),not eqo(AI,AI1,_),eqo(ACI,ACI2,_).
 :- label(T1,X,_,_,_,_),label(T2,X2,_,_,_,_),eqo(X,X2,_),not i(T1,3,T2,3),val(T1,3,PRJX2),val(T2,3,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- artist(_,X,_,_,_,_,_,_,_,_,_,_,G,_,_),artist(_,X2,_,_,_,_,_,_,_,_,_,_,G1,_,_),G!=G1,not empty(G),eqo(X,X2,_).
 :- artist(_,X,_,_,BY,_,_,_,_,_,_,_,_,_,_),artist(_,X2,_,_,BY1,_,_,_,_,_,_,_,_,_,_),BY!=BY1,not empty(BY),eqo(X,X2,_).
 :- artist(_,X,_,_,_,_,_,_,_,_,_,_,_,ARI,_),artist(_,X2,_,_,_,_,_,_,_,_,_,_,_,ARI1,_),not eqo(ARI,ARI1,_),not empty(ARI),not empty(ARI1),eqo(X,X2,_).
 :- area(_,X,_,ART,_),area(_,X2,_,ART1,_),ART1!=ART,not empty(ART),eqo(X,X2,_).
 :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2,_),not i(T1,4,T2,4),val(T1,4,PRJX2),val(T2,4,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- artist_credit(T1,X,_,_,_,_),artist_credit(T2,X2,_,_,_,_),eqo(X,X2,_),not i(T1,3,T2,3),val(T1,3,PRJX2),val(T2,3,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- artist_credit(T1,X,_,_,_,_),artist_credit(T2,X2,_,_,_,_),eqo(X,X2,_),not i(T1,4,T2,4),val(T1,4,PRJX2),val(T2,4,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2,_),not i(T1,6,T2,6),val(T1,6,PRJX2),val(T2,6,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- medium(_,X,REI,_,_,_),medium(_,X2,REI1,_,_,_),not eqo(REI,REI1,_),eqo(X,X2,_).
 :- medium(_,X,_,P,_,_),medium(_,X2,_,P1,_,_),P!=P1,not empty(P),eqo(X,X2,_).
 :- medium(_,X,_,_,F,_),medium(_,X2,_,_,F1,_),F!=F1,not empty(F),eqo(X,X2,_).
 :- place(_,X,_,_,_,ARI,_,_),place(_,X2,_,_,_,ARI1,_,_),not eqo(ARI,ARI1,_),not empty(ARI),not empty(ARI1),eqo(X,X2,_).
 :- release_group(TU1,X,_,_,_),release_group(TU2,X2,_,_,_),eqo(X,X2,_),not i(TU1,4,TU2,4),val(TU1,4,PRJX2),val(TU2,4,PRJY2),not empty(PRJX2),not empty(PRJY2),TU1 != TU2.
 :- artist(T1,_,_,_,_,_,_,_,_,_,_,_,G,_,_),not empty(G),val(T1,11,"Group").
 :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2,_),not i(T1,11,T2,11),val(T1,11,PRJX2),val(T2,11,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
 :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2,_),not i(T2,6,T1,6),val(T2,6,PRJX2),val(T1,6,PRJY2),not empty(PRJX2),not empty(PRJY2),T2 != T1.
 :- release(_,X,_,_,_,_,_,_,LA,_,_),release(_,X2,_,_,_,_,_,_,LA1,_,_),LA!=LA1,not empty(LA),eqo(X,X2,_).
 :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2,_),not i(T1,9,T2,9),val(T1,9,PRJX2),val(T2,9,PRJY2),not empty(PRJX2),not empty(PRJY2),T1 != T2.
eqo(X,Y,0) :- eqo(X,Z,_), eqo(Z,Y,_).
eqo(X,Y,0) :- eqo(Y,X,_).
eqo(X,T1,Y,T2,0) :- eqo(X,T1,Z,T3,_), eqo(Z,T3,Y,T2,_).
eqo(X,T1,Y,T2,0) :- eqo(Y,T2,X,T1,_).
{eqo(X,Y,R); neqo(X,Y,R)}=1 :- activeo(X,Y,R).
{eqv(X,T1,Y,T2,R); neqv(X,T1,Y,T2,R)}=1 :- activev(X,T1,Y,T2,R).
empty(nan). empty("nan").empty("ーーー").
val(T1,I1,V) :- eqv(T1,I1,T2,I2,R), proj(T2,I2,V).

#heuristic neqv(X,T1,Y,T2,R). [1,false]

#heuristic neq(X,Y,R). [1,false]
#minimize{1@1,X,Y,R:neqo(X,Y,R)}.
#minimize{1@1,X,T1,Y,T2,R:neqv(X,T1,Y,T2,R)}.
#show.
#show(track,V1,V11):track(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9),track(V10,V11,V12,V13,V14,V15,V16,V17,V18,V19),eqo(V1,V11,R),V1!=V11.
#show(recording,V1,V7):recording(V0,V1,V2,V3,V4,V5),recording(V6,V7,V8,V9,V10,V11),eqo(V1,V7,R),V1!=V7.
#show(medium,V1,V7):medium(V0,V1,V2,V3,V4,V5),medium(V6,V7,V8,V9,V10,V11),eqo(V1,V7,R),V1!=V7.
#show(artist_credit,V1,V7):artist_credit(V0,V1,V2,V3,V4,V5),artist_credit(V6,V7,V8,V9,V10,V11),eqo(V1,V7,R),V1!=V7.
#show(release_group,V1,V6):release_group(V0,V1,V2,V3,V4),release_group(V5,V6,V7,V8,V9),eqo(V1,V6,R),V1!=V6.
#show(release,V1,V12):release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10),release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21),eqo(V1,V12,R),V1!=V12.
#show(artist,V1,V16):artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14),artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29),eqo(V1,V16,R),V1!=V16.
#show(area,V1,V6):area(V0,V1,V2,V3,V4),area(V5,V6,V7,V8,V9),eqo(V1,V6,R),V1!=V6.
#show(place,V1,V9):place(V0,V1,V2,V3,V4,V5,V6,V7),place(V8,V9,V10,V11,V12,V13,V14,V15),eqo(V1,V9,R),V1!=V9.
#show(label,V1,V7):label(V0,V1,V2,V3,V4,V5),label(V6,V7,V8,V9,V10,V11),eqo(V1,V7,R),V1!=V7.