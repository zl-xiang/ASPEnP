 eqv(T1,6,T2,6) :- track(T1,X,_,_,_,_,_,_,_,_),track(T2,X2,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,6,NA2),val(T2,6,NA12),@sim(NA2,NA12)>=95.
eqv(T1,8,T2,8) :- track(T1,X,_,_,P,_,_,_,_,_),track(T2,X2,_,_,P,_,_,_,_,_),eqo(X,X2),not empty(P).
eqo(X,Y) :- X!=Y,track(T1,X,RI,_,P,_,_,_,_,_),track(T2,Y,RI2,_,P,_,_,_,_,_),eqo(RI,RI2),not empty(P),val(T1,6,PRJ5),val(T2,6,PRJ5),not empty(PRJ5).
eqo(X,Y) :- X!=Y,track(T1,X,_,MI,_,_,_,_,_,_),track(T2,Y,_,MI2,_,_,_,_,_,_),eqo(MI,MI2),val(T1,6,PRJ4),val(T2,6,PRJ4),not empty(PRJ4),val(T1,8,PRJ7),val(T2,8,PRJ7),not empty(PRJ7).
eqo(X,Y) :- X!=Y,track(T1,X,_,_,_,_,_,ACI,_,_),track(T2,Y,_,_,_,_,_,ACI2,_,_),val(T1,6,PRJ3),val(T2,6,PRJ3),not empty(PRJ3),eqo(ACI,ACI2),val(T1,8,PRJ7),val(T2,8,PRJ7),not empty(PRJ7).
eqv(T1,4,T2,4) :- recording(T1,X,_,_,_,_),recording(T2,X2,_,_,_,_),eqo(X,X2).
eqv(T1,2,T2,2) :- recording(T1,X,_,_,_,_),recording(T2,X2,_,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqo(X,Y) :- X!=Y,recording(T1,X,_,ACI,_,V),recording(T2,Y,_,ACI2,_,V),val(T1,2,PRJ3),val(T2,2,PRJ3),not empty(PRJ3),eqo(ACI,ACI2),val(T1,4,PRJ7),val(T2,4,PRJ7),not empty(PRJ7),not empty(V).
eqo(X,Y) :- X!=Y,medium(_,X,REI,P,_,_),medium(_,Y,REI2,P,_,_),eqo(REI,REI2),not empty(P).
eqv(T1,4,T2,4) :- medium(T1,X,_,_,_,_),medium(T2,X2,_,_,_,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,Y,_,_,_,_,_,_,_,_,_),val(T1,5,PRJ3),val(T2,5,PRJ3),not empty(PRJ3).
eqv(T1,4,T2,4) :- release(T1,X,_,_,_,_,S,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,4,NA2),val(T2,4,NA12),@sim(NA2,NA12)>=95.
eqv(T1,5,T2,5) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,6,T2,6) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,7,T2,7) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,8,T2,8) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,9,T2,9) :- release(T1,X,_,_,_,_,_,_,_,_,_),release(T2,X2,_,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,8,PRJ3),val(T2,8,PRJ3),not empty(PRJ3).
eqo(X,Y) :- X!=Y,release_group(T1,X,_,_,_),release_group(T2,Y,NA2,_,_),release(_,REI,X2,_,NA2,_,_,_,_,_,_),release(_,REI2,Y2,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,2,PRJ6),val(T2,2,PRJ6),not empty(PRJ6),eqo(Y,Y2),eqo(REI,REI2).
eqv(T1,2,T2,2) :- release_group(T1,X,_,_,_),release_group(T2,X2,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqv(T1,4,T2,4) :- release_group(T1,X,_,_,_),release_group(T2,X2,_,_,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,release_group(_,X,_,ACI,_),release_group(_,Y,_,ACI2,_),release(_,REI,X2,_,_,_,_,_,_,_,_),release(_,REI2,Y2,_,_,_,_,_,_,_,_),eqo(X,X2),eqo(ACI,ACI2),eqo(Y,Y2),eqo(REI,REI2).
eqo(X,Y) :- artist(_,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(_,Y,_,_,_,_,_,_,_,_,_,_,_,_,_),artist_credit_name(_,ACI,P,X2,_),artist_credit_name(_,ACI2,P,Y2,_),eqo(X,X2),eqo(Y,Y2),eqo(ACI,ACI2),not empty(P).
eqv(T1,2,T2,2) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqv(T1,4,T2,4) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,7,T2,7) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,11,T2,11) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,12,T2,12) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,X2,_,_,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,2,T2,4) :- artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist_credit_name(T2,_,_,X2,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,area(T1,X,_,_,_),area(T2,Y,NA2,_,_),place(_,PI,NA2,_,_,X2,_,_),place(_,PI2,_,_,_,Y2,_,_),eqo(X,X2),val(T1,2,PRJ6),val(T2,2,PRJ6),not empty(PRJ6),val(T1,3,PRJ9),val(T2,3,PRJ9),not empty(PRJ9),eqo(Y,Y2),eqo(PI,PI2).
eqv(T1,2,T2,2) :- area(T1,X,_,_,_),area(T2,X2,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqv(T1,3,T2,3) :- area(T1,X,_,_,_),area(T2,X2,_,_,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,label(T1,X,_,_,ARI,_),label(T2,Y,_,_,ARI2,_),val(T1,2,PRJ3),val(T2,2,PRJ3),not empty(PRJ3),val(T1,3,PRJ6),val(T2,3,PRJ6),not empty(PRJ6),eqo(ARI,ARI2).
eqv(T1,2,T2,2) :- label(T1,X,_,_,_,_),label(T2,X2,_,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqv(T1,3,T2,3) :- label(T1,X,_,_,_,_),label(T2,X2,_,_,_,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,place(T1,X,_,_,_,ARI,_,_),place(T2,Y,_,_,_,ARI2,_,_),val(T1,2,PRJ3),val(T2,2,PRJ3),not empty(PRJ3),val(T1,3,PRJ6),val(T2,3,PRJ6),not empty(PRJ6),val(T1,4,PRJ9),val(T2,4,PRJ9),not empty(PRJ9),eqo(ARI,ARI2).
eqv(T1,2,T2,2) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=95.
eqv(T1,3,T2,3) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2).
eqv(T1,4,T2,4) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2),val(T1,4,ADD2),val(T2,4,ADD12),@sim(ADD2,ADD12)>=95.
eqv(T1,6,T2,6) :- place(T1,X,_,_,_,_,_,_),place(T2,X2,_,_,_,_,_,_),eqo(X,X2).
eqo(X,Y) :- X!=Y,artist_credit(T1,X,_,AC,RC,_),artist_credit(T2,Y,_,AC,RC,_),artist_credit_name(_,X2,P,AI,_),artist_credit_name(_,Y2,P,AI2,_),eqo(X,X2),not empty(AC),not empty(RC),eqo(Y,Y2),not empty(P),eqo(AI,AI2),val(T1,2,NA5),val(T2,2,NA15),@sim(NA5,NA15)>=95.
eqv(T1,4,T2,4) :- artist_credit_name(T1,ACI,P,AI,_),artist_credit_name(T2,ACI2,P,AI2,_),eqo(ACI,ACI2),not empty(P),eqo(AI,AI2).
eqo(X,Y) :- X!=Y,artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,ARI,_),artist(T2,Y,_,_,_,_,_,_,_,_,_,_,_,ARI2,_),eqo(ARI,ARI2),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=95.
eqo(X,Y) :- X!=Y,release(T1,X,RGI,_,_,_,_,_,_,_,_),release(T2,Y,RGI2,_,_,_,_,_,_,_,_),eqo(RGI,RGI2),val(T1,6,PRJ6),val(T2,6,PRJ6),not empty(PRJ6),val(T1,4,NA3),val(T2,4,NA13),@sim(NA3,NA13)>=90.
eqo(X,Y) :- X!=Y,release_group(T1,X,_,ACI,_),release_group(T2,Y,_,ACI2,_),eqo(ACI,ACI2),val(T1,2,NA23),val(T2,2,NA33),@sim(NA23,NA33)>=90.
eqo(X,Y) :- X!=Y,artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,Y,_,_,_,_,_,_,_,_,_,_,_,_,_),val(T1,4,PRJ5),val(T2,4,PRJ5),not empty(PRJ5),val(T1,11,PRJ8),val(T2,11,PRJ8),not empty(PRJ8),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=90.
eqo(X,Y) :- X!=Y,artist(T1,X,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,Y,_,_,_,_,_,_,_,_,_,_,_,_,_),val(T1,12,PRJ7),val(T2,12,PRJ7),not empty(PRJ7),val(T1,2,NA3),val(T2,2,NA13),val(T1,3,SN5),val(T2,3,SN15),@sim(NA3,NA13)>=90,@sim(SN5,SN15)>=90.
eqo(X,Y) :- X!=Y,track(T1,X,_,_,P,N,_,_,_,IDT),track(T2,Y,_,_,P,N,_,_,_,IDT),not empty(P),not empty(N),val(T1,8,PRJ7),val(T2,8,PRJ7),not empty(PRJ7),not empty(IDT),val(T1,6,NA3),val(T2,6,NA13),@sim(NA3,NA13)>=85.
eqo(X,Y) :- X!=Y,recording(T1,X,_,_,_,V),recording(T2,Y,_,_,_,V),val(T1,4,PRJ5),val(T2,4,PRJ5),not empty(PRJ5),not empty(V),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=85.
eqo(X,Y) :- X!=Y,recording(T1,X,_,_,_,_),recording(T2,Y,_,_,_,_),track(_,TI,X2,_,_,_,_,_,_,_),track(_,TI2,Y2,_,_,_,_,_,_,_),eqo(X,X2),eqo(Y,Y2),eqo(TI,TI2),val(T1,2,NA5),val(T2,2,NA15),@sim(NA5,NA15)>=85.
eqo(X,Y) :- X!=Y,release(T1,X,_,ACI,_,_,_,_,_,_,_),release(T2,Y,_,ACI2,_,_,_,_,_,_,_),eqo(ACI,ACI2),val(T1,4,NA3),val(T2,4,NA13),@sim(NA3,NA13)>=90.
eqo(X,Y) :- X!=Y,artist_credit(T1,X,_,AC,RC,_),artist_credit(T2,Y,_,AC,RC,_),artist_credit_name(T3,X2,P,_,_),artist_credit_name(T4,Y2,P,_,_),eqo(X,X2),not empty(AC),not empty(RC),eqo(Y,Y2),not empty(P),val(T1,2,NA5),val(T2,2,NA15),val(T3,4,NA27),val(T4,4,NA37),@sim(NA5,NA15)>=90,@sim(NA27,NA37)>=90.
eqo(X,Y) :- X!=Y,label(T1,X,_,_,_,_),label(T2,Y,_,_,_,_),val(T1,3,PRJ5),val(T2,3,PRJ5),not empty(PRJ5),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=90.
eqo(X,Y) :- X!=Y,label(T1,X,_,_,_,_),label(T2,Y,_,_,_,_),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=95.
eqo(X,Y) :- X!=Y,place(T1,X,_,_,_,_,_,_),place(T2,Y,_,_,_,_,_,_),val(T1,6,PRJ3),val(T2,6,PRJ3),not empty(PRJ3).
eqo(X,Y) :- X!=Y,place(T1,X,_,_,_,ARI,_,_),place(T2,Y,_,_,_,ARI2,_,_),eqo(ARI,ARI2),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=90.
eqo(X,Y) :- X!=Y,area(T1,X,_,_,END),area(T2,Y,_,_,END),val(T1,3,PRJ5),val(T2,3,PRJ5),not empty(PRJ5),not empty(END),val(T1,2,NA3),val(T2,2,NA13),@sim(NA3,NA13)>=90.
eqv(T1,6,T2,6) :- track(T1,X,_,_,_,_,_,_,_,_),track(T2,X2,_,_,_,_,_,_,_,_),eqo(X,X2),val(T1,6,NA2),val(T2,6,NA12),@sim(NA2,NA12)>=95.
eqo(X,Y) :- X!=Y,place(T1,X,_,_,_,ARI,_,_),place(T2,Y,_,_,_,ARI2,_,_),val(T1,2,PRJ3),val(T2,2,PRJ3),not empty(PRJ3),val(T1,3,PRJ6),val(T2,3,PRJ6),not empty(PRJ6),eqo(ARI,ARI2).
eqv(T1,3,T2,3) :- area(T1,_,_,_,END),area(T2,_,_,_,END),not empty(END),val(T1,2,NA2),val(T2,2,NA12),@sim(NA2,NA12)>=90.
eqv(T1,I1,T2,I2) :- eqv(T1,I1,T3,I3), eqv(T3,I3,T2,I2).
eqv(T1,I1,T2,I2) :- eqv(T2,I2,T1,I1).
val(T1,I1,V) :- eqv(T1,I1,T2,I2), proj(T2,I2,V).
%!trace_rule{"(%,%) is transitivly closed by (%,%) - (%,%)", X,Z,X,Y,Z,Y}.
eqo(X,Y) :- eqo(X,Z), eqo(Z,Y).
eqo(X,Y) :- eqo(Y,X).
empty(nan). empty("nan").empty("ーーー").
%!show_trace {eq(X,Y,I)}.
#show(track,V1,V11):track(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9),track(V10,V11,V12,V13,V14,V15,V16,V17,V18,V19),eqo(V1,V11),V1!=V11.
#show(recording,V1,V7):recording(V0,V1,V2,V3,V4,V5),recording(V6,V7,V8,V9,V10,V11),eqo(V1,V7),V1!=V7.
#show(medium,V1,V7):medium(V0,V1,V2,V3,V4,V5),medium(V6,V7,V8,V9,V10,V11),eqo(V1,V7),V1!=V7.
#show(artist_credit,V1,V7):artist_credit(V0,V1,V2,V3,V4,V5),artist_credit(V6,V7,V8,V9,V10,V11),eqo(V1,V7),V1!=V7.
#show(release_group,V1,V6):release_group(V0,V1,V2,V3,V4),release_group(V5,V6,V7,V8,V9),eqo(V1,V6),V1!=V6.
#show(release,V1,V12):release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10),release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21),eqo(V1,V12),V1!=V12.
#show(artist,V1,V16):artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14),artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29),eqo(V1,V16),V1!=V16.
#show(area,V1,V6):area(V0,V1,V2,V3,V4),area(V5,V6,V7,V8,V9),eqo(V1,V6),V1!=V6.
#show(place,V1,V9):place(V0,V1,V2,V3,V4,V5,V6,V7),place(V8,V9,V10,V11,V12,V13,V14,V15),eqo(V1,V9),V1!=V9.
#show(label,V1,V7):label(V0,V1,V2,V3,V4,V5),label(V6,V7,V8,V9,V10,V11),eqo(V1,V7),V1!=V7.
#show(release_group,name,V0,2,release_group,name,V5,2): release_group(V0,V1,V2,V3,V4), release_group(V5,V6,V7,V8,V9), eqv(V0,2,V5,2), V0 != V5 .
#show(artist,artist_type,V0,11,artist,artist_type,V15,11): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29), eqv(V0,11,V15,11), V0 != V15 .
#show(release,barcode,V0,5,release,barcode,V11,5): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,5,V11,5), V0 != V11 .
#show(release,language,V0,8,release,language,V11,8): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,8,V11,8), V0 != V11 .
#show(label,name,V0,2,label,name,V6,2): label(V0,V1,V2,V3,V4,V5), label(V6,V7,V8,V9,V10,V11), eqv(V0,2,V6,2), V0 != V6 .
#show(place,name,V0,2,place,name,V8,2): place(V0,V1,V2,V3,V4,V5,V6,V7), place(V8,V9,V10,V11,V12,V13,V14,V15), eqv(V0,2,V8,2), V0 != V8 .
#show(artist,name,V0,2,artist_credit_name,name,V15,4): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist_credit_name(V15,V16,V17,V18,V19), eqv(V0,2,V15,4), V0 != V15 .
#show(medium,format,V0,4,medium,format,V6,4): medium(V0,V1,V2,V3,V4,V5), medium(V6,V7,V8,V9,V10,V11), eqv(V0,4,V6,4), V0 != V6 .
#show(label,label_type,V0,3,label,label_type,V6,3): label(V0,V1,V2,V3,V4,V5), label(V6,V7,V8,V9,V10,V11), eqv(V0,3,V6,3), V0 != V6 .
#show(artist,end_date_year,V0,7,artist,end_date_year,V15,7): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29), eqv(V0,7,V15,7), V0 != V15 .
#show(artist,gender,V0,12,artist,gender,V15,12): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29), eqv(V0,12,V15,12), V0 != V15 .
#show(area,name,V0,2,area,name,V5,2): area(V0,V1,V2,V3,V4), area(V5,V6,V7,V8,V9), eqv(V0,2,V5,2), V0 != V5 .
#show(artist,begin_date_year,V0,4,artist,begin_date_year,V15,4): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29), eqv(V0,4,V15,4), V0 != V15 .
#show(release_group,type,V0,4,release_group,type,V5,4): release_group(V0,V1,V2,V3,V4), release_group(V5,V6,V7,V8,V9), eqv(V0,4,V5,4), V0 != V5 .
#show(release,packaging,V0,7,release,packaging,V11,7): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,7,V11,7), V0 != V11 .
#show(recording,name,V0,2,recording,name,V6,2): recording(V0,V1,V2,V3,V4,V5), recording(V6,V7,V8,V9,V10,V11), eqv(V0,2,V6,2), V0 != V6 .
#show(recording,length,V0,4,recording,length,V6,4): recording(V0,V1,V2,V3,V4,V5), recording(V6,V7,V8,V9,V10,V11), eqv(V0,4,V6,4), V0 != V6 .
#show(release,script,V0,9,release,script,V11,9): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,9,V11,9), V0 != V11 .
#show(release,status,V0,6,release,status,V11,6): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,6,V11,6), V0 != V11 .
#show(area,area_type,V0,3,area,area_type,V5,3): area(V0,V1,V2,V3,V4), area(V5,V6,V7,V8,V9), eqv(V0,3,V5,3), V0 != V5 .
#show(place,place_type,V0,3,place,place_type,V8,3): place(V0,V1,V2,V3,V4,V5,V6,V7), place(V8,V9,V10,V11,V12,V13,V14,V15), eqv(V0,3,V8,3), V0 != V8 .
#show(place,coordinates,V0,6,place,coordinates,V8,6): place(V0,V1,V2,V3,V4,V5,V6,V7), place(V8,V9,V10,V11,V12,V13,V14,V15), eqv(V0,6,V8,6), V0 != V8 .
#show(place,address,V0,4,place,address,V8,4): place(V0,V1,V2,V3,V4,V5,V6,V7), place(V8,V9,V10,V11,V12,V13,V14,V15), eqv(V0,4,V8,4), V0 != V8 .
#show(release,name,V0,4,release,name,V11,4): release(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10), release(V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21), eqv(V0,4,V11,4), V0 != V11 .
#show(track,name,V0,6,track,name,V10,6): track(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9), track(V10,V11,V12,V13,V14,V15,V16,V17,V18,V19), eqv(V0,6,V10,6), V0 != V10 .
#show(track,length,V0,8,track,length,V10,8): track(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9), track(V10,V11,V12,V13,V14,V15,V16,V17,V18,V19), eqv(V0,8,V10,8), V0 != V10 .
#show(artist_credit_name,name,V0,4,artist_credit_name,name,V5,4): artist_credit_name(V0,V1,V2,V3,V4), artist_credit_name(V5,V6,V7,V8,V9), eqv(V0,4,V5,4), V0 != V5 .
#show(artist,name,V0,2,artist,name,V15,2): artist(V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14), artist(V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29), eqv(V0,2,V15,2), V0 != V15 .