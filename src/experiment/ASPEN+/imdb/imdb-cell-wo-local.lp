% hard
%!trace_rule {"title_basics (%,%,%,%) are merged because really similar primary titles (%,%) , original titles (%,%) and joins on (type:%,year:%,genre:%)", X,TC1, Y,TC2, PT1, PT2, OT1,OT2, TT, YE, GEN}.
eqo(X,Y) :- title_basics(TU1,X,TT,PT1,OT1,IA,YE,GEN), 
            title_basics(TU2,Y,TT,PT2,OT2,IA,YE,GEN),
            sim(PT1,PT2,S1), S1>=98,
            sim(OT1,OT2,S2), S2>=98.

%!trace_rule {"title_basics (%,%,%,%) are merged because similar primary titles (%,%) and joins on (year:%,genre:%), with alias information that have similar title (%,%) and join on region and ordering (%,%)", X,TC1, Y,TC2, PT1, PT2, YE, GEN, T1, T2, RE,O}.
eqo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), 
        title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE,GEN),
        sim(PT1,PT2,S1), S1>=95, 
        title_akas(TU3,X, O, T1, RE, IO1), title_akas(TU4,Y, O, T2, RE, IO2), 
        sim(T1,T2,S3), S3>=95.

eqo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), 
        title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE1,GEN),
        sim(PT1,PT2,S1), S1>=95, 
        title_principals(TU3,X,O,N,C), title_principals(TU4,Y,O,N,C),
        not empty(GEN).
        

%%%%%%%%%% what's the problem here, adding this rule the procedure started to ground slow
%!trace_rule {"name_basics (%,%) are merged because similar PNs (%,%) and works in the same crew C (%) of two merged titles (%,%) ", NC1, NC2, PN1, PN2, C, TC1, TC2}.
eqo(X,Y) :- name_basics(TU1,X,PN1,PP1), name_basics(TU2,Y,PN2,PP2),
            sim(PN1,PN2,S2), S2>=95,  
            title_principals(TU3,TC,O,X,C), title_principals(TU4,TC,O,Y,C).

eqo(X,Y):- name_basics(TU1,X,PN,PP), name_basics(TU2,Y,PN,PP).
            

% soft rules
% s1# if names of two movies are reasonably simiar and released in the same year, then is possibly the same movie
%!trace_rule {"title_basics (%,%,%,%) activated because of similar primary titles (% , %) and released in the same year (%)", X,TC1,Y,TC2, PT1,PT2}.
activeo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), 
            title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE,GEN),
            sim(PT1,PT2,S1), S1>=90.
%-trace_rule {"title_basics (%,%) activated because of really similar original titles (% , %)", TC1,TC2, C1,C2}.
%eqo(X,Y) :- title_basics(TU1,X,TC1,TT1,PT1,OT1,IA1,YE1,GEN1), 
 %           title_basics(TU2,Y,TC2,TT2,PT2,OT2,IA2,YE2,GEN2),
  %          sim(OT1,OT2,S1), S1>=98.


activeo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), 
        title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE1,GEN1),
        sim(PT1,PT2,S1), S1>=90, 
        title_principals(TU3,X,O1,N,C), title_principals(TU4,Y,O2,N,C1).


%!trace_rule {"title_basics (%,%) activated because of similar title (%) and (%) and joins on genre (%), same ratings (%)", TC1, TC2, PT1, PT2, GEN, AR}.
activeo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE1,GEN), 
            title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE2,GEN),
            sim(PT1,PT2,S1), S1>=90, sim(OT1,OT2,S2), S2>=90, 
            title_ratings( TU3, X, AR, VO1), title_ratings(TU4, Y, AR, VO2).


% s2#  simlar titles and similar AKAS for the same region
% hard rules for title
%!trace_rule {"title_basics (%,%) activated because of similar title % and % , similar AKA title % and % on the same region %", TC1, TC2, PT1, PT2 T1, T2, RE}.
activeo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN1), 
            title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE,GEN2),
            sim(PT1,PT2,S1), S1>=90, 
            % TODO, tuple id is not needed if not entities of targeting relations
            title_akas(TU3,X, O1, T1, RE, IO1), title_akas(TU4,Y, O2, T2, RE, IO2), 
            sim(T1,T2,S3), S3>=90. %  maybe can be grouped by language

activeo(X,Y) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN1), 
            title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE,GEN2),
            sim(OT1,OT2,S1), S1>=90, 
            % TODO, tuple id is not needed if not entities of targeting relations
            title_akas(TU3,X, O1, T1, RE, IO1), title_akas(TU4,Y, O2, T2, RE, IO2), 
            sim(T1,T2,S3), S3>=90. %  maybe can be grouped by language




% added title merge
activeo(X,Y) :- title_basics(TU1,X,TT,PT1,OT1,IA,YE1,GEN1), 
            title_basics(TU2,Y,TT,PT2,OT2,IA,YE2,GEN2), sim(PT1,PT2,S), S>=98.

% s5# name basic. similar names, same primary professions
%!trace_rule {"name_basics (%,%) activated because similar name (%, %) and employed in the same profession (%)", NC1,NC2 , PN1,PN2, PP}.
activeo(X,Y) :- name_basics(TU1,X,PN1,PP), name_basics(TU2,Y,PN2,PP), not empty(PP),
           sim(PN1,PN2,S2), S2>=90.

activeo(X,Y) :- name_basics(TU1,X,PN1,PP1), name_basics(TU2,Y,PN2,PP2),
           sim(PN1,PN2,S2), S2>=98.

%%%%%%%%%%%%%%
% eqv(TU3,3,TU4,3) :- title_akas(TU3, X, O, T1, RE, IO), title_akas(TU4, X, O, T2, RE, IO), sim(T1,T2,S), S>=95.

% activev(TU3,3,TU4,3) :- title_akas(TU3, X, O, T1, RE, IO1), title_akas(TU4, X, O, T2, RE, IO2), sim(T1,T2,S), S>=85.

% activev(TU3,3,TU4,3) :- title_akas(TU3, X, O, T1, RE, IO1), title_akas(TU4, X, O, T2, RE, IO2), title_basics(TU1,X,TT1,PT1,OT1,IA1,YE1,GEN), 
%             title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE2,GEN), sim(OT1,OT2,S2), S2>=85.

% activev(TU3,3,TU4,3) :- title_akas(TU3, X, O, T1, RE, IO1), title_akas(TU4, X, O, T2, RE, IO2), title_basics(TU1,X,TT1,PT1,OT1,IA1,YE1,GEN), 
%             title_basics(TU2,Y,TT2,PT2,OT2,IA2,YE2,GEN), sim(PT1,PT2,S2), S2>=85.

% eqv(TU1,2,TU2,2) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), sim(TT1,TT2,S), S>=95.
% activev(TU1,2,TU2,2) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), sim(TT1,TT2,S), S>=90.
% activev(TU1,2,TU2,2) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), sim(PT1,PT2,S), S>=95.
% activev(TU1,2,TU2,2) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), sim(OT1,OT2,S), S>=95.
% activev(TU1,2,TU2,2) :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN), sim(PT1,PT2,S), S>=90.

% % title_basics tid,tconst,titleType,primaryTitle,originalTitle,isAdult,startYear,genres
% no difference
% :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), 
%         TT1!=TT2.


% unsat inconsistent different versions
% :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), 
%         YE!=YE1.


% % reduced a lot of recall
% inconsistent, different versions
% :- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), 
%         GEN!=GEN1.

% unsat
% :- title_akas(TU3, X, O, T1, RE, IO), title_akas(TU4,X, O, T2, RE, IO), T1!=T2.



% tb merge has to be joined on at least one of the attributes
:- title_basics(TU1,X,TT1,PT1,OT1,IA1,YE,GEN), title_basics(TU2,X,TT2,PT2,OT2,IA2,YE1,GEN1), 
        TT1!=TT2, IA1!=IA2, YE!=YE1, GEN!=GEN1.
