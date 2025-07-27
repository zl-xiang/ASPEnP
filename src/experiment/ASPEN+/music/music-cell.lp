%%%%%%%%%%% hard rules

% track(id, recording, medium, position, number, name, artist_credit, length, is_data_track)
% it is a merge if two track-tuples on the same position P of the same medium eq(MI,MI1), and they have similar names NA, NA1
eqo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI1,MI,P,N1,NA1,ACI1,L1,IDT1), sim(NA,NA1,S),S>=95.


% it is a merge if two track-tuples on the same position P of the same medium eq(MI,MI1), and they have similar names NA, NA1
eqo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI1,MI1,P1,N1,NA1,ACI,L1,IDT1),sim(NA,NA1,S),S>=95.

% recording(id, name, artist_credit, length, video)
% it is a merge if two recording-tuples have the same artist_credit eq(ACI,ACI1) and similar names and the same length L and is_video V
eqo(X,Y):-recording(TU1,X,NA,ACI,L,V),recording(TU2,Y,NA1,ACI,L,V),sim(NA,NA1,S),S>=90.

% medium(id, release, position, format, track_count,)
% it is a merge if two medium-tuples have the same release eq(REI,REI1) and are of the same position P
eqo(X,Y):-medium(TU1,X,REI,P,F,TC),medium(TU2,Y,REI,P,F,TC).

% release(id, release_group, artist_credit, name, barcode, status, packaging, language, script, quality,)
% it is a merge if two release-tuples have the same barcode
eqo(X,Y):-release(TU1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(TU2,Y,RGI1,AC1,NA1,B,S1,PA1,LA1,SC1,Q1).

% release_group(id, name, artist_credit, type,)
% it is a merge if two release_group-tuples have the same release eq(REI,REI1)
eqo(X,Y):-release_group(TU3,X,NA3,AC,TY),release_group(TU4, Y,NA4,AC1,TY1),release(TU1,REI,X,AC2,NA2,B2,S2,PA2,LA2,SC2,Q2),release(TU2,REI,Y,AC3,NA1,B3,S3,PA3,LA3,SC3,Q3).


eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), 
        artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P,Y,NA5).

% artist(id, name, sort_name, begin_date_year, begin_date_month, begin_date_day, end_date_year, end_date_month, end_date_day, ended, artist_type, gender, area, comment, )
% it is a merge if two artist-tuples appear in the same artist_credit eq(ACI,ACI1) and are of the same position P
% eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT,G1,ARI1,C1), sim(NA,NA1,S), S>=90, artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P,Y,NA5), sim(NA4,NA5,S2), S2>=90.


% eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT,G1,ARI1,C1), sim(SN,SN1,S), S>=90, artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P,Y,NA5), sim(NA4,NA5,S2), S2>=90.


% eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT,G,ARI1,C1), sim(NA,NA1,S), S>=95.
% eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT,G,ARI1,C1), sim(SN,SN1,S), S>=95.


% eqo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), 
%         artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P,Y,NA5),sim(NA,NA1,S), S>=95.
% activeo(X,Y):-artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P,Y,NA5).

% area(id, name, area_type, ended)
% it is a merge if two area-tuples have the same area type ART, and have the same place eq(PI,PI1), and have similar names NA,NA1
activeo(X,Y):- area(TU3,X,NA,ART,END),area(TU4,Y,NA1,ART1,END1), place(TU1,PI,NA2,PT,ADD,X,CD,END2),place(TU2,PI,NA3,PT1,ADD1,Y,CD1,END3).
eqo(X,Y):- area(TU3,X,NA,ART,END),area(TU4,Y,NA1,ART1,END1), place(TU1,PI,NA2,PT,ADD,X,CD,END2),place(TU2,PI,NA3,PT1,ADD1,Y,CD1,END3), sim(NA, NA1, S), S>=95.

% area(id, name, area_type, ended)
% it is a merge if two area-tuples have the same area type ART, and have the same place eq(PI,PI1), and have similar names NA,NA1
eqo(X,Y):- area(TU3,X,NA,ART,END),area(TU4,Y,NA1,ART1,END3), label(TU1,LI,NA2,LT,X,END2),label(TU2,LI,NA3,LT1,Y,END4), sim(NA, NA1, S), S>=95.
activeo(X,Y):- area(TU3,X,NA,ART,END),area(TU4,Y,NA1,ART1,END3), label(TU1,LI,NA2,LT,X,END2),label(TU2,LI,NA3,LT1,Y,END4).

eqo(X,Y):- area(TU3,X,NA,ART,END),area(TU4,Y,NA1,ART,END1), sim(NA, NA1, S), S>=95.

% label(id, name, label_type, area, ended,)
% it is a merge if two label-tuples belong to the same area eq(ARI,ARI1) and have the same label type LT, and have similar names NA,NA1
eqo(X,Y):-label(TU1,X,NA,LT,ARI,END1),label(TU2,Y,NA1,LT,ARI,END2),sim(NA,NA1,S),S>=90.


eqo(X,Y):- place(TU1,X,NA,PT,ADD,ARI,CD,END),place(TU2,Y,NA1,PT,ADD1,ARI,CD1,END1),not empty(PT),sim(NA,NA1,S),S>=90.

%eqo(X,Y):-place(TU1,X,NA,PT,ADD,ARI1,CD,END),place(TU2,Y,NA1,PT,ADD1,ARI2,CD1,END1),not empty(PT),eq(ARI1,ARI2),sim(NA,NA1,S),S>=90.
%%%%%%%%%%%%

% [ADDED] when similarity join is invalidated for track
eqo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI1,MI,P,N1,NA1,ACI,L1,IDT1). 

%%%%%% new %%%%%%%
eqo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI,MI,P,N1,NA1,ACI1,L1,IDT1). 
% eqo(X,Y):-track(T1,TR,RI,MI,P,N,NA,X,L,IDT),track(T2,TR1,RI1,MI,P1,N1,NA1,Y,L1,IDT1),sim(NA,NA1,S),S>=90. 


% [ADDED]  invalidated similarity, add rule check artist and release
%!trace_rule{" artist_credit (%,%) are merged since have the same recordings (%,%)", X,Y,RE,RE1}.
eqo(X,Y):- 
artist_credit(TU3, X,NA,AC,RC,C),artist_credit(TU4, Y,NA1,AC1,RC1,C1), 
recording(TU1,RE,NA2,X,L,V),recording(TU2,RE,NA3,Y,L1,V1).

% [ADDED]  invalidated similarity, add rule check artist and release
%!trace_rule{" artist_credit (%,%) are merged since they have the same release_group (%,%)", X,Y,RG,RG1}.
eqo(X,Y):-artist_credit(TU3, X,NA,AC,RC,C),artist_credit(TU4, Y,NA1,AC1,RC1,C1), 
release_group(TU1,RG,NA2,X,TY),release_group(TU2,RG,NA3,Y,TY1).

% [ADDED]  invalidated similarity, add rule check artist and release
%!trace_rule{" artist_credit (%,%) are merged since they have the same release (%,%) from (%,%)", X,Y,REI,REI1,X1,Y1}.
eqo(X,Y):-
        artist_credit(TU3, X,NA,AC,RC,C),artist_credit(TU4, Y,NA1,AC1,RC1,C1), 
        release(TU1,REI,RGI,X,NA5,B,ST,PA,LA,SC,Q), 
        release(TU2,REI,RGI1,Y,NA6,B1,ST1,PA1,LA1,SC1,Q1).


% [ADDED]  invalidated similarity, add rule check artist and release
%!trace_rule{" artist_credit (%,%) are merged since they have the same track (%,%)", X,Y,TR,TR1}.
eqo(X,Y):-
artist_credit(TU3, X,NA,AC,RC,C),artist_credit(TU4, Y,NA1,AC1,RC1,C1), 
track(TU1,TR,RI,MI,P,N,NA2,X,L,IDT),track(TU2,TR,RI1,MI1,P1,N1,NA3,Y,L1,IDT1).
       % artist_credit(TU1,X,NA,AC,RC,C),artist_credit(TU2,Y,NA1,AC1,RC1,C1),sim(NA,NA1,S),S>=85.
%%%%%%%%%%% soft rules

%activeo(X,Y):-artist_credit(TU1,X,NA,AC,RC,C),artist_credit(TU2,Y,NA1,AC1,RC1,C1), sim(NA,NA1,S),S>=85, 
       % artist_credit_name(TU3,X,P,AI,NA2),artist_credit_name(TU4,Y,P,AI,NA3). % v4 added conditions

activeo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), 
        artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P1,Y,NA5),sim(NA,NA1,S), S>=80.

activeo(X,Y):- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), 
        artist_credit_name(TU3,ACI,P,X,NA4),artist_credit_name(TU4,ACI,P1,Y,NA5),sim(NA4,NA5,S), S>=80.

% medium(id, release, position, format, track_count,)
% it is a merge if two medium-tuples have the same release eq(REI,REI1) and are of the same position P
activeo(X,Y):-medium(TU1,X,REI,P,F,TC),medium(TU2,Y,REI,P,F1,TC1).

% it is likely a merge if two artist-tuples are in the same area eq(ARI,ARI1) and have simialr names NA,NA1
activeo(X,Y):-artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI,C1),
         sim(NA,NA1,S),S>=95.

% it is likely a merge if two release-tuples belong to the same release_group eq(RGI,RGI1) and have similar names NA,NA1
activeo(X,Y):-release(TU1,X,RGI,AC,NA,B,ST,PA,LA,SC,Q),release(TU2,Y,RGI,AC1,NA1,B1,ST,PA1,LA1,SC1,Q1),sim(NA,NA1,S),S>=90.


% it is likely a merge if two artist-tuples have the same born year BY and the same artist type AT and have similar names NA,NA1,
%%% problematic
activeo(X,Y):-artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(TU2,Y,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT,G1,ARI1,C1),sim(NA,NA1,S),S>=90.


%---
% [ADDED] make soft,  add rule check track and reference count
%trace_rule{" artist_credit (%,%) are merged since they have similar names (%,%) and the same artist on (%,%) on the position %", X,Y,NA,NA1,AI,AI1,P}.
activeo(X,Y):-artist_credit(TU1,X,NA,AC,RC,C),artist_credit(TU2,Y,NA1,AC1,RC1,C1), sim(NA,NA1,S),S>=85,  % [20240408] lowered threshold from 90 to 85
        artist_credit_name(TU3,X,P,AI,NA2),artist_credit_name(TU4,Y,P,AI,NA3). % v4 added conditions


% [ADDED]
activeo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI1,MI1,P1,N1,NA1,ACI1,L,IDT1),sim(NA,NA1,S), S>=95.

% it is likely a merge if two track-tuples have the same position G and the same number N and the same length L and the same is_data_track and similar names NA,NA1
activeo(X,Y):-track(T1,X,RI,MI,P,N,NA,ACI,L,IDT),track(T2,Y,RI1,MI1,P,N,NA1,ACI1,L,IDT),sim(NA,NA1,S),S>=85.


% it is likely a merge if two recording-tuples have the same length L and is_video V and similar names NA,NA1
activeo(X,Y):-recording(TU1,X,NA,ACI,L,V),recording(TU2,Y,NA1,ACI1,L,V),sim(NA,NA1,S),S>=85.

% [ADDED]
% h3 - [make soft]
activeo(X,Y):-recording(TU1,X,NA,ACI,L,V),recording(TU2,Y,NA1,ACI,L1,V),
        sim(NA,NA1,S), S>=85.

% it is likely a merge if two recording-tuples have the same track eq(TI,TI1) and similar names NA,NA1
activeo(X,Y):-recording(TU1,X,NA,ACI,L1,V1),recording(TU2,Y,NA1,ACI1,L2,V2),track(TU3,TI,X,MI,P,N,NA2,ACI2,L3,IDT),track(TU4,TI,Y,MI1,P1,N1,NA3,ACI3,L4,IDT1),sim(NA,NA1,S),S>=85.

% it is likely a merge if two release-tuples have the same artist_credit eq(ACI,ACI1) and similar names NA,NA1
activeo(X,Y):-release(TU1,X,RGI,ACI,NA,B,ST,PA,LA,SC,Q),release(TU2,Y,RGI1,ACI,NA1,B1,ST1,PA1,LA1,SC1,Q1),sim(NA,NA1,S),S>=90.


% really costly without sim
% [ADDED] make soft, when similarity join is invalidated for release
activeo(X,Y):-release(TU1,X,RGI,ACI,NA,B,ST,PA,LA,SC,Q),
        release(TU2,Y,RGI,ACI,NA1,B1,ST1,PA1,LA1,SC1,Q1).


% it is likely a merge if two release_group-tuples have the same artist_credit eq(ACI,ACI1) and have similar names NA2,NA3
activeo(X,Y):-release_group(TU1,X,NA2,ACI,TY),release_group(TU2,Y,NA3,ACI,TY1),sim(NA2,NA3,S),S>=85.



% [ADDED] soft, guessing when no artist_credit and no release merge could be looked at
activeo(X,Y):-release_group(TU1,X,NA2,ACI,TY),release_group(TU2,Y,NA3,ACI1,TY), sim(NA2,NA3,S), S>=90.




% it is likely a merge if two label-tuples have the same label type GT and similar names NA,NA1 
activeo(X,Y):-label(TU1,X,NA,GT,ARI,END1),label(TU2,Y,NA1,GT,ARI1,END2),sim(NA,NA1,S),S>=90.

% [Modified]
% it is likely a merge if two label-tuples have very similar names NA,NA1 
activeo(X,Y):-label(TU1,X,NA,GT,ARI,END),label(TU2,Y,NA1,GT1,ARI1,END),sim(NA,NA1,S),S>=90.

% [ADDED]
% it is likely a merge if two label-tuples have the same area ARI,ARI1 and less similar names NA,NA1 
activeo(X,Y):-  label(TU1,X,NA,GT,ARI,END1),label(TU2,Y,NA1,GT1,ARI,END2), sim(NA,NA1,S),S>=90.

% it is likely a merge if two place-tuples have the same coordinate CD
activeo(X,Y):-place(TU1,X,NA,PT,ADD1,ARI1,CD,END),place(TU2,Y,NA1,PT1,ADD2,ARI2,CD,END1).

% it is likely a merge if two place-tuples are in the same area eq(ARI1,ARI2) and have similar names NA,NA1
activeo(X,Y):-place(TU1,X,NA,PT,ADD1,ARI,CD1,END),place(TU2,Y,NA1,PT1,ADD2,ARI,CD2,END1),sim(NA,NA1,S),S>=90.


%  [ADDED]
% [20250407] same place type and similar names
activeo(X,Y):-place(TU1,X,NA,PT,ADD1,ARI,CD1,END),place(TU2,Y,NA1,PT,ADD2,ARI1,CD2,END1),sim(NA,NA1,S),S>=90.

%  [ADDED]
% [20250407] modified place name similarity threshold, removed condition to have the same place type
activeo(X,Y):-place(TU1,X,NA,PT,ADD1,ARI1,CD1,END),place(TU2,Y,NA1,PT1,ADD2,ARI2,CD2,END1), sim(NA,NA1,S), S>=85, sim(ADD1,ADD2,S2),S2>=85.

% h27
% trace_rule{" area (%,%)-(%,%) actived since they have similar names (%,%):% and join on (area type:%, end:%)", X,ARI1,Y,ARI2,NA,NA1,S,ART,END}.
activeo(X,Y):-area(TU1,X,NA,ART,END),area(TU2,Y,NA1,ART,END),sim(NA,NA1,S), S>=85.

% activeo(X,Y):-area(TU1,X,NA,ART,END),area(TU2,Y,NA1,ART,END),sim(NA,NA1,S), S>=95.


%  [ADDED]
% [20250408] together with name merge to resolve unsatisification
% activeo(X,Y):-area(TU1,X,NA,ART,END),area(TU2,Y,NA,ART,END1).


% [ADDED] soft merge, area conditioned on artist, lower name similarity
% trace_rule{" area (%,%)-(%,%) actived since they have similar names (%,%):% and join on (area type:%, end:%)", X,ARI1,Y,ARI2,NA,NA1,S,ART,END}.
activeo(X,Y):-area(TU1,X,NA,ART,END),area(TU2,Y,NA1,ART1,END1),
        artist(TU3,AI,NA2,SN,BY,BM,BD,EY,EM,ED,END2,AT,G,X,C2), % sim(NA,NA1,S), S>=85, % [20250407] removed threshold
        artist(TU4,AI,NA3,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END3,AT1,G1,Y,C3).

% [ADDED] soft merge, area conditioned on label
% trace_rule{" area (%,%)-(%,%) actived since they have similar names (%,%):% and join on (area type:%, end:%)", X,ARI1,Y,ARI2,NA,NA1,S,ART,END}.
%activeo(X,Y):-area(TU1,X,NA,ART,END),area(TU2,Y,NA1,ART1,END1), sim(NA,NA1,S), S>=90, 
 %       label(LI,NA2,GT,X,END2),label(LI,NA3,GT1,Y,END3).


% [ADDED] soft merge, artist conditioned on names, when info is incomplete
activeo(X,Y):-artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C), empty(G), empty(C), empty(ARI), empty(BY), empty(AT),
        artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(NA,NA1,S), S>=97, sim(SN,SN1,S1), S1>=97.


%%%%%%%%%%%%%%%%%%%%%%%%%%%

% % address
eqv(T1,4,T2,4):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(ADD,ADD1,S1), S1>=90.
activev(T1,4,T2,4):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI,CD1,END1).
activev(T1,4,T2,4):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD,END1).
activev(T1,4,T2,4):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT,ADD1,ARI1,CD1,END1).


%% place type
eqv(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(NA,NA1,S), S>=90, sim(PT,PT1,S1), S1>=95.
eqv(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD,END1),  sim(PT,PT1,S1), S1>=95.
eqv(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD,ARI1,CD1,END1),  sim(PT,PT1,S1), S1>=95.

activev(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(NA,NA1,S), S>=85, sim(PT,PT1,S1), S1>=80.
activev(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(PT,PT1,S1), S1>=90.
activev(T1,3,T2,3):- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(ADD,ADD1,S), S>=85, sim(PT,PT1,S1), S1>=85.

% % label type

eqv(T1,3,T2,3):- label(T1,X,NA,LT,ARI,END1),label(T2,X,NA1,LT1,ARI1,END2), sim(LT,LT1,S2), S2>= 95.
% % name
% % activev(T1,2,T2,2):-area(T1,X,NA,ART,END),area(T2,X,NA1,ART1,END1).
activev(T1,3,T2,3):-label(T1,X,NA,LT,ARI,END1),label(T2,X,NA1,LT1,ARI1,END2), sim(LT,LT1,S),S>=85.

%% lead to worse performance
activev(T1,3,T2,3):- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1).
%% added
eqv(T1,4,T2,4):- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1), sim(NA,NA1,S2),S2>=95, sim(RC,RC1,S), S>= 95.
activev(T1,4,T2,4):- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1), sim(RC,RC1,S), S>= 80.
activev(T1,4,T2,4):- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC,RC1,C1).
activev(T1,4,T2,4):- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1),sim(NA,NA1,S), S>= 85.

% % same place, same address
eqv(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD,ARI1,CD1,END1).
% % same place, very similar names
eqv(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT,ADD1,ARI1,CD1,END1), sim(NA,NA1,S), S>=95.

activev(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(CD,CD1,S), S>=90.
% % similar place name and address
activev(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,Y,NA1,PT1,ADD1,ARI1,CD1,END1), sim(NA,NA1,S), S>=90, sim(ADD,ADD1,S2),S2>=90.
% % same address
activev(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,Y,NA1,PT1,ADD,ARI1,CD1,END1).
% % same place
activev(T1,6,T2,6):-place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1).
% activev(TU1,4,TU2,4):- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1),sim(TY,TY1,S),S>=90.
% activev(TU1,4,TU2,4):- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI,TY1).

eqv(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
        artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(NA,NA1,S), S>=95, sim(AT,AT1,S2), S2>=95.

%eqv(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
 %        artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(G,G1,S2), S2>=95.

eqv(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,X,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1),  sim(NA,NA1,S1), S1>=95, sim(G,G1,S2), S2>=95.

activev(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1),   sim(G,G1,S2), S2>=85.

activev(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1),  sim(SN,SN1,S1), S1>=85.
activev(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1),  sim(NA,NA1,S1), S1>=85.

activev(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
         artist(TU2,X,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1).


% %% does not take effect
% activev(TU1,12,TU2,12) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,Y,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1).%, sim(G,G1,S2), S2>=85.

activev(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
        artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(NA,NA1,S), S>=85.

activev(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
        artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(AT,AT1,S), S>=85.

% eqv(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), , sim(NA,NA1,S2), S2>=95, sim(BY,BY1,S), S>=95.

% eqv(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), , sim(SN,SN1,S2), S2>=95, sim(BY,BY1,S), S>=95.

% activev(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(BY,BY1,S), S>=85.

% activev(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(NA,NA1,S), S>=85.

% activev(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(SN,SN1,S), S>=85.

% activev(TU1,4,TU2,4) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT,G,ARI1,C1), sim(BY,BY1,S), S>=80.

% activev(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), sim(SN,SN1,S), S>=85.

% % % same born year
% activev(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1).

% % % same gender
% activev(TU1,11,TU2,11) :- artist(TU1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),
%         artist(TU2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G,ARI1,C1).

eqv(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1), sim(TY,TY1,S), S>=95.
eqv(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI,TY1), sim(TY,TY1,S), S>=90.
eqv(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1), sim(NA2,NA3,S1), S1>=90, sim(TY,TY1,S), S>=90.

activev(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI,TY1), sim(TY,TY1,S), S>=80.
activev(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1), sim(NA2,NA3,S), S>=85, sim(TY,TY1,S1), S1>=80.
activev(TU1,4,TU2,4) :- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1), sim(TY,TY1,S1), S1>=85.

%%%%%%% for mucc
% activev(T1,6,T2,6) :- release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), sim(S,S1,SI), SI>=85.

% activev(T1,9,T2,9) :- release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), sim(SC,SC1,SI), SI>=85.

eqv(T1,5,T2,5) :- release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), sim(B,B1,SI), SI>=95.
activev(T1,5,T2,5) :- release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,Y,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), sim(NA,NA1,SI1), SI1>=85, sim(B,B1,SI2), SI2>=90.

% gained some percision 79 -> 84
eqv(T1,3,T2,3) :- area(T1,X,NA,ART,END),area(T2,X,NA1,ART1,END1),sim(NA,NA1,S2), S2>=95, sim(ART,ART1,S),S>=95.
activev(T1,3,T2,3) :- area(T1,X,NA,ART,END),area(T2,X,NA1,ART1,END1),sim(ART,ART1,S),S>=85.
activev(T1,3,T2,3) :- area(T1,X,NA,ART,END),area(T2,X,NA1,ART1,END1),sim(NA,NA1,S),S>=85.


eqv(T1,4,T2,4) :- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(ADD,ADD1,S), S>=95.
eqv(T1,4,T2,4) :- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD,END1).
activev(T1,4,T2,4) :- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1),sim(CD,CD1,S),S>=90.
activev(T1,4,T2,4) :- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1), sim(ADD,ADD1,S), S>=85.

% medium format
eqv(TU1,4,TU2,4) :- medium(TU1,X,REI,P,F,TC),medium(TU2,X,REI1,P1,F1,TC1), sim(F,F1,S), S>= 95.

activev(TU1,4,TU2,4) :- medium(TU1,X,REI,P,F,TC),medium(TU2,X,REI1,P1,F1,TC1), sim(F,F1,S), S>= 85.

%%%%%%%%%%% denials
% reject when a release merge have different barcodes if not empty
:-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),B!=B1,not empty(B).


% trace_rule{" release merge (%,%)-(%,%) is rejected since they have different release group (%,%)-(%,%)", X,REI,Y,REI1,B,B1,RG,RGI,RG1,RGI1}.
:- release(TU1, X,RGI,AC,NA,B,S,PA,LA,SC,Q), release(TU2, X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), RGI!=RGI1.

:- release(TU1,X,RGI,AC,NA,B,S,PA,LA,SC,Q), release(TU2, X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1), AC!=AC1, not empty(AC), not empty(AC1).



% violated
% :-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),S1!=S,not empty(S1),not empty(S).

% violated
% :-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),PA!=PA1,not empty(PA1),not empty(PA).
:- recording(TU1,X,NA,ACI,L,V),recording(TU2,X,NA1,ACI1,L1,V1),ACI!=ACI1, not empty(ACI),  not empty(ACI1).

:- track(TU1,X,RI,MI,P,N,NA,ACI,L,IDT),track(TU2,X,RI1,MI1,P1,N1,NA1,ACI1,L1,IDT1), ACI!=ACI1, not empty(ACI),  not empty(ACI1).

:- label(TU1,X,NA,GT,ARI,END1),label(TU2, X,NA1,GT1,ARI1,END2),  not empty(ARI), not empty(ARI1), ARI!=ARI1.


:- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1),ACI!=ACI1, not empty(ACI),  not empty(ACI1).

% 3
:- artist_credit_name(TU1,ACI,P,AI,NA2),artist_credit_name(TU2,ACI,P,AI1,NA3), not empty(P), AI!=AI1.

 % higher precision without not empty conditions
% 4
:- label(T1,X,NA,GT,ARI,END1),label(T2,X,NA1,GT1,ARI1,END2),GT!=GT1, not empty(GT).

%5
% #9 unsatisfiable without merging
:- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(T2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), G!=G1.

%6
% #10 unsatisfiable without merging
% :- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(T2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), BY!=BY1,  not empty(BY).

%7
:- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(T2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), ARI!=ARI1, not empty(ARI), not empty(ARI1).


% #12 unsatisfiable without merging
:- area(T1,X,NA,ART,END),area(T2,X,NA1,ART1,END1),ART1!=ART, not empty(ART).

% #13 unsatisfiable without merging
:- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1),ADD!=ADD1, not empty(ADD).
% 8
:- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1), AC!=AC1, not empty(AC).

% 9
:- artist_credit(T1,X,NA,AC,RC,C),artist_credit(T2,X,NA1,AC1,RC1,C1), RC!=RC1, not empty(RC).

% 10
% #cell unsatisfiable without merging
:- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1),CD!=CD1, not empty(CD).


% 11
:- medium(T1,X,REI,P,F,TC),medium(T2,X,REI1,P1,F1,TC1),REI!=REI1.
% 12
:- medium(T1,X,REI,P,F,TC),medium(T2,X,REI1,P1,F1,TC1),P!=P1, not empty(P).


% 13
% #18 unsatisfiable without merging
:- medium(T1,X,REI,P,F,TC),medium(T2,X,REI1,P1,F1,TC1),F!=F1, not empty(F).

% 14
:- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1),ARI!=ARI1, not empty(ARI), not empty(ARI1).

% 15
%
:- release_group(TU1,X,NA2,ACI,TY),release_group(TU2,X,NA3,ACI1,TY1),TY!=TY1, not empty(TY).

% 16
% :- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,"Group",G,ARI,C),not empty(G).


% 17
% #21 unsatisfiable without merging
:- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,AT,G,ARI,C),artist(T2,X,NA1,SN1,BY1,BM1,BD1,EY1,EM1,ED1,END1,AT1,G1,ARI1,C1), AT!=AT1, not empty(AT).
% 
%:- artist(T1,X,NA,SN,BY,BM,BD,EY,EM,ED,END,"Other",G,ARI,C),not empty(G).


% 18
%:-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),S1!=S,not empty(S).

% 19
%:-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),LA!=LA1, not empty(LA).

% 20
%:-release(T1,X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(T2,X,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),SC!=SC1, not empty(SC).

% 21
:- place(T1,X,NA,PT,ADD,ARI,CD,END),place(T2,X,NA1,PT1,ADD1,ARI1,CD1,END1),PT!=PT1, not empty(PT).