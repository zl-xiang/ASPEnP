27130,id-935365,id-228964,id-247640,The Yearning,9399747358620,Official,Jewel Case,English,Latin,1


29578,rec-334787-dup-0,rec-480488-dup-0,id-287538,Beautifuj House,77990380o108,Officil,,Englisph,Ladin,1


28466,rec-558850-dup-0,rec-167203-dup-0,id-1,The Wilf One,00777794q0622,Ovicial,Jewel Case,Englsh,Lain,1


26103,id-288848,id-631469,id-140460,The Sun Will Come,,Official,,English,Latin,1


29696,rec-1140806-dup-0,rec-1148417-dup-1,id-1,滾石30青春音樂記事簿 CD17 畢業旅行,4710149653703,Officisl,Jevvel Case,Chineste,Han Trditional variant,1


25296,id-1140806,id-1148417,id-1,滾石30青春音樂記事簿 CD17 畢業旅行,4710149653703,Official,Jewel Case,Chinese,Han Traditional variant,1


29692,rec-1140806-dup-1,rec-1148417-dup-1,id-1,滾石30青春音樂記事簿 CD|7 畢業旅行,4710149653703,Officyal,Jewebl Case,Chineswe,Han Traditional variajt,1


29203,rec-996437-dup-1,rec-574006-dup-0,id-1,Clu1> V Volume 2,939860321q926,Offic'lal,,Englisb,Ladin,1

28888,rec-996437-dup-0,rec-574006-dup-0,id-1,Club V Volime 2,939860321q926,Offical,,Engklish,La5in,1

% why these two cells are not merged?

25296,id-1140806,id-1148417,id-1,滾石30青春音樂記事簿 CD17 畢業旅行,4710149653703,Official,Jewel Case,Chinese,Han Traditional variant,1

29692,rec-1140806-dup-1,rec-1148417-dup-1,id-1,滾石30青春音樂記事簿 CD|7 畢業旅行,4710149653703,Officyal,Jewebl Case,Chineswe,Han Traditional variajt,1

25296=29696

29692=25296

eqv(29696,6,29696,6).
eqv(29696,6,25296,6). eqo("34:rec-1140806-dup-0","34:id-1140806").
eqv(29696,7,25296,7).
eqv(29696,7,29696,7).

eqo("34:rec-1140806-dup-0","34:rec-1140806-dup-1"). -> why this didnt trigger local rule?

time python -u mains_explain_.py -c -l ./experiment/5-uni/cora/cora.lp  --main  --ternary --presimed --schema cora --typed_eval  --ub-guarded --opt maxcard --debug --no_show > ./log/alt-opt/cora/maxe-c/cora-maxec-wc.log 



time python -u mains_explain_.py -c -l ./experiment/5-uni/dblp/dblp.lp  --main  --ternary --presimed --schema dblp --typed_eval  --ub-guarded --opt maxcard --debug --no_show > ./log/alt-opt/dblp/maxe-c/dblp-maxec-wc.log 