
%eq_pm_stats(PID11,SID,BST,EF) :- poke_stats(T,PID1,SID,BST,EF), pokemon(X,PID1,IDT1,SPE1,HE1,WE1,BE1,O1,IDF1), 
 %                   eq(X,XA), pokemon(XA,PID11,IDT11,SPE11,HE11,WE11,BE11,O11,IDF11), poke_stats(T2,PID11,SID,BST,EF).

%not_same_stats(X,Y) :-  poke_stats(T,PID11,SID,BST,EF), pokemon(X,PID1,IDT1,SPE1,HE1,WE1,BE1,O1,IDF1), eq(X,XA),
 %                       pokemon(XA,PID11,IDT11,SPE11,HE11,WE11,BE11,O11,IDF11), 
  %                      poke_stats(T2,PID22,SID,BST2,EF2), pokemon(Y,PID2,IDT2,SPE2,HE2,WE2,BE2,O2,IDF2), eq(Y,YA),
   %                     pokemon(YA,PID22,IDT22,SPE22,HE22,WE22,BE22,O22,IDF22), BST!=BST2.

%not_same_type(X,Y) :-  poke_type(TID1,PID11,TPID1,S), pokemon(X,PID1,IDT1,SPE1,HE1,WE1,BE1,O1,IDF1), eq(X,XA),
 %                       pokemon(XA,PID11,IDT11,SPE11,HE11,WE11,BE11,O11,IDF11), 
  %                     poke_type(TID2,PID22,TPID2,S2), pokemon(Y,PID2,IDT2,SPE2,HE2,WE2,BE2,O2,IDF2), eq(Y,YA),
   %                     pokemon(YA,PID22,IDT22,SPE22,HE22,WE22,BE22,O22,IDF22), TPID1!=TPID2.                

% pair of pokemon is a merge if they have exactly the same (set of) stats and of the same (set of) types
%eqo(X,Y) :- pokemon(X,PID1,IDT1,SPE1,HE1,WE1,BE,O1,IDF),
 %          pokemon(Y,PID2,IDT2,SPE2,HE2,WE2,BE,O2,IDF),
  %         sim(IDT1,IDT2,S),S>=95, 
   %        not empty(BE),
    %       not not_same_stats(X,Y),
     %      not not_same_type(X,Y), not empty(IDF).


% two abilities are a merge if they can be obtained by the same pokemon PID1,PID2 on the same ability slot SL 
eqo(X,Y) :-  ability(TU1,X,GEN1,IMS1),ability(TU2,Y,GEN2,IMS2), 
           poke_ability(TU3, PID,X,IH1,SL), 
           poke_ability(TU4, PID,Y,IH2,SL).

% low coverage
% two items are the same if they belong to the same category CT, and have similar names NA1,NA2 in the same local language LL, and can be held by the same pokemon PID1,PID2 
% and with the same rarity R
eqo(X,Y) :-  item(TU1, X,CT,CO1,FP1,FE1),item(TU2, Y,CT,CO2,FP2,FE2),
                item_name(TU3, X,LL,NA1),
                item_name(TU4, Y,LL,NA2),
                sim(NA1,NA2,S2),S2>=98,
               poke_item(TU5, PID,VER1,X,R),
               poke_item(TU6,PID,VER2,Y,R).

% acurate but really low coverage
% two species are the same if the have the same super species EFS1,EFS2 and have the same gender rate GR
% and the same shape SH and the same habitat and belong to the same generation GEN with the same capture rate CR
% and have similar names NA1, NA2 in the same local language LL
eqo(X,Y) :- species(TU1, X,GEN,EFS,EC1,CL1,SH,HB,GR,CR,BH1,IB1,HC1,HGD1,GRR1,FS1,IL1,IM1,CO1),
           species(TU2, Y,GEN,EFS,EC2,CL2,SH,HB,GR,CR,BH2,IB2,HC2,HGD2,GRR2,FS2,IL2,IM2,CO2),
           spec_name(TU3, X,LL,NA1,GN1),
           spec_name(TU4, Y,LL,NA2,GN2), sim(NA1,NA2,S2), S2>=95.



% acurate by low coverage
% two moves are the same if they are of the same type TP, have the same power PW and can be learnt by the same 
% pokemon PID1, PID2, and have similar name NA1, NA2 in the same local language LL
eqo(X,Y):- move(TU1, X,GEN1,TP,PW,PP1,ACC1,PRI1,TAG1,DC1,EF,EFC1,CT1,CE1,SCE1), 
        move(TU2, Y,GEN2,TP,PW,PP2,ACC2,PRI2,TAG2,DC2,EF,EFC2,CT2,CE2,SCE2), 
        poke_move(TU3, PID,VER1,X,PMM1,LV,O),
        poke_move(TU4, PID,VER2,Y,PMM2,LV,O). % by the same pokemon

% acurate but low coverage
% two moves are the same if they are of the same type TP, and have the same PP, accuarcy ACC
%  power PW, priority PRI,  damage class DC,  effect EF
eqo(X,Y):- move(TU1, X,GEN1,TP,PW,PP,ACC,PRI,TAG1,DC,EF,EFC1,CT1,CE1,SCE1), 
        move(TU2, Y,GEN2,TP,PW,PP,ACC,PRI,TAG2,DC,EF,EFC2,CT2,CE2,SCE2),
        move_name(TU3, X,LL,NA1),
        %eq(Y,YA), ability(YA,AID22,IDT22,GEN22,IMS22), 
        move_name(TU4, Y,LL,NA2),
        sim(NA1,NA2,S), S>=95.

% two species are the same if they have same pokemon PID1,PID2
eqo(X,Y) :- species(TU1, X,GEN1,EFS1,EC1,CL1,SH1,HB1,GR1,CR1,BH1,IB1,HC1,HGD1,GRR1,FS1,IL1,IM1,CO1),
           species(TU2, Y,GEN2,EFS2,EC2,CL2,SH2,HB2,GR2,CR2,BH2,IB2,HC2,HGD2,GRR2,FS2,IL2,IM2,CO2),
           pokemon(TU3, PID,N1,X,HE1,WE1,BE1,IDF1),
           pokemon(TU4, PID,N2,Y,HE2,WE2,BE2,IDF2).


 % not accurate    
% two pokemons are the same if they have the same ability AID1,AID2, and the same is hidden IH on the same ability slot SL 
% and belong to the same species and is default form IDF
activeo(X,Y) :- pokemon(TU1, X,N1,SID1,HE,WE,BE,IDF),
           pokemon(TU2, Y,N2,SID2,HE1,WE1,BE1,IDF),
           sim(N1,N2,S),S>=95,
           poke_ability(TU3, X,AID,IH,SL), 
           poke_ability(TU4, Y,AID,IH,SL).


% not accurate and low coverage
% two pokemons are likely the same if the belong to the same species SID1,SID2, and have the same 
% height HE, same weight WE, and have the same type TP on the same type slot SL
activeo(X,Y) :- pokemon(TU1, X,N1,SID,HE,WE,BE1,IDF),
           pokemon(TU2, Y,N2,SID,HE2,WE2,BE2,IDF), 
           %not empty(HE),
           %not empty(WE), 
           sim(N1,N2,S), S>=95,
           poke_type(TU3, X,TP,SL),poke_type(TU4, Y,TP,SL).
           %not empty(IDF). % added

% increases the grounding time significantly (without eq(SID1,SID2))
% not really useful
% tomod
activeo(X,Y) :- pokemon(TU1, X,N1,SID1,HE,WE,BE1,IDF),
           pokemon(TU2, Y,N2,SID2,HE2,WE2,BE2,IDF), 
           % eq(SID1,SID2),
           sim(N1,N2,S), S>=90,
           %not empty(HE),
           %not empty(WE),
           poke_ability(TU3, X,AID,IH1,SL1), 
           poke_ability(TU4, Y,AID,IH2,SL1),
           poke_type(TU5, X,TP,SL),poke_type(TU6, Y,TP,SL).


% increases coverage, but precision dropped
% two abilities are the same if they have similar name NA1,NA2 in the same local language LL
% and similar description FT1,FT2 in the same language L
activeo(X,Y) :-  ability(TU1, X,GEN,IMS1),ability(TU2, Y,GEN2,IMS2),
        ability_name(TU3, X,LL,NA1),
        ability_name(TU4, Y,LL,NA2),
        sim(NA1,NA2,S), S>=90, 
        ability_desc(TU5, X,VER1,L,FT1),
        ability_desc(TU6, Y,VER2,L,FT2),
        sim(FT1,FT2,S1), S1>=90.

activeo(X,Y):- move(TU1, X,GEN1,TP1,PW1,PP1,ACC1,PRI1,TAG1,DC1,EF1,EFC1,CT1,CE1,SCE1), 
        move(TU2, Y,GEN2,TP2,PW2,PP2,ACC2,PRI2,TAG2,DC2,EF2,EFC2,CT2,CE2,SCE2), 
        poke_move(TU3, PID,VER1,X,PMM1,LV,O),
        poke_move(TU4, PID,VER2,Y,PMM2,LV,O). % by the same pokemon


%%%% soft rules


% boost coverage, but accuracy dropped by (almost) half
% two items are the same if the have the same category CT, and similar names NA1, NA2 in the same local language
% and similar descriptions FT1, FT2 in the same language L
% activeo(X,Y) :-  item(X,CT,CO1,FP1,FE1),item(Y,CT,CO2,FP2,FE2),not empty(CT),
%        item_name(X,LL,NA1),
%        item_name(Y,LL,NA2),
%        sim(NA1,NA2,S), S>=95, not empty(LL),
%        item_desc(X,VER1,L,FT1),
%        item_desc(Y,VER2,L,FT2),
%         not empty(L), sim(FT1,FT2,S1), S1>=95.

activeo(X,Y) :-  item(TU1, X,CT,CO1,FP1,FE1),item(TU2, Y,CT,CO2,FP2,FE2),
        item_name(TU3, X,LL,NA1),
        item_name(TU4, Y,LL,NA2),
        sim(NA1,NA2,S), S>=98, 
        item_desc(TU5, X,VER1,L,FT1),
        item_desc(TU6, Y,VER2,L,FT2),
        sim(FT1,FT2,S1), S1>=95.


% this is expensive, 300s grounding time increase
% but really accurate and decent coverage
% two species are the same if they have similar name NA1,NA2 in the same language LL and similar descriptions in the same language L
activeo(X,Y) :-  species(TU1, X,GEN1,EFS1,EC1,CL1,SH1,HB1,GR1,CR1,BH1,IB1,HC1,HGD1,GRR1,FS1,IL1,IM1,CO1),
           species(TU2, Y,GEN2,EFS2,EC2,CL2,SH2,HB2,GR2,CR2,BH2,IB2,HC2,HGD2,GRR2,FS2,IL2,IM2,CO2),
           % not empty(GEN),
           spec_desc(TU3, X,VER1,L,FT1), 
           spec_desc(TU4, Y,VER2,L,FT2), sim(FT1,FT2,S), S>=90,
           spec_name(TU5, X,LL,NA1,GN1),
           spec_name(TU6, Y,LL,NA2,GN2), sim(NA1,NA2,S2), S2>=95.
           
% not useful, and decrease the precision          
% two moves are likely the same if they have similar name NA1,NA2 in the same language LL and can be learnt by the same pokemon 
% similar descriptions in the same language L
activeo(X,Y) :-  move(TU1, X,GEN1,TP,PW,PP1,ACC1,PRI1,TAG1,DC,EF1,EFC1,CT1,CE1,SCE1), 
        move(TU2, Y,GEN2,TP,PW,PP2,AC2C,PRI2,TAG2,DC1,EF2,EFC2,CT2,CE2,SCE2),
        %eq(X,XA), ability(XA,AID11,IDT11,GEN11,IMS11), 
        move_name(TU3,X,LL,NA1),
        %eq(Y,YA), ability(YA,AID22,IDT22,GEN22,IMS22), 
        move_name(TU4,Y,LL,NA2),
        %eq(X,X1), eq(Y,Y1),
        %eq(X,X2), eq(Y,Y2),
        %poke_move(PID1,VER3,X2,PMM1,LV1,O1),
        %poke_move(PID2,VER4,Y2,PMM2,LV2,O2),
        %eq(PID1,PID2),
        sim(NA1,NA2,S), S>=90.

%%%%%%%%%%
% eqv(TU1,2,TU2,2) :- pokemon(TU1, X,N1,SID,HE,WE,BE1,IDF),
%            pokemon(TU2, X,N2,SID,HE2,WE2,BE2,IDF2), sim(N1,N2,S), S>=95.

% activev(TU1,2,TU2,2) :- pokemon(TU1, X,N1,SID,HE,WE,BE1,IDF),
%            pokemon(TU2, X,N2,SID,HE2,WE2,BE2,IDF2), sim(N1,N2,S), S>=90.

% activev(TU1,2,TU2,2) :- pokemon(TU1, X,N1,SID1,HE,WE,BE1,IDF),
%            pokemon(TU2, X,N2,SID2,HE,WE,BE2,IDF2), sim(N1,N2,S), S>=90.

% activev(TU1,2,TU2,2) :- pokemon(TU1, X,N1,SID,HE,WE,BE1,IDF),
%             pokemon(TU2, X,N2,SID,HE,WE,BE2,IDF2).  

% activev(TU1,2,TU2,2) :- pokemon(TU1, X,N1,SID,HE,WE,BE1,IDF),
%            pokemon(TU2, X,N2,SID,HE,WE,BE,IDF2).  

:- pokemon(TU1, X,N1,SPE1,HE1,WE1,BE1,IDF1),
   pokemon(TU2, X,N2,SPE2,HE2,WE2,BE2,IDF2),          
  SPE1!= SPE2.

:- poke_type(TU1,X,TPID1,S), 
    poke_type(TU2, X,TPID2,S), TPID1!=TPID2.          

:- poke_stats(TU1, X,SID,BST,EF),
   poke_stats(TU2, X,SID,BST2,EF2), 
   BST!=BST2.       

% d1: big drop of recall : 84 -> 69
:- pokemon(TU1, X,N1,SPE1,HE1,WE1,BE1,IDF1),
   pokemon(TU2, X,N2,SPE2,HE2,WE2,BE2,IDF2),          
   N1!= N2.

% d2: does not impact accuracy
:- spec_name(TU5, X,LL,NA1,GN1), spec_name(TU6, X,LL,NA2,GN2), NA1 != NA2.


% d3: improved slightly precision
:- item_name(TU5, X,LL,NA1), item_name(TU6, X,LL,NA2), NA1 != NA2.

% d4: improved slightly precision
:- ability_name(TU5, X,LL,NA1), ability_name(TU6, X,LL,NA2), NA1 != NA2.

% d5: improved slightly precision
:- move_name(TU5, X,LL,NA1), move_name(TU6, X,LL,NA2), NA1 != NA2.

% d6: improved slightly precision
:- poke_ability(TU1,P,A1,IH1,SL), poke_ability(TU2,P,A2,IH2,SL), A1 != A2.


% d7: does nothing
% % same species evolve from different species
:- species(TU1, X,GEN,EFS1,EC1,CL1,SH,HB,GR,CR,BH1,IB1,HC1,HGD1,GRR1,FS1,IL1,IM1,CO1),
species(TU1, X,GEN2,EFS2,EC2,CL2,SH2,HB2,GR2,CR2,BH2,IB2,HC2,HGD2,GRR2,FS2,IL2,IM2,CO2), not empty(EFS1), not empty(EFS2), EFS1!=EFS2.
          


