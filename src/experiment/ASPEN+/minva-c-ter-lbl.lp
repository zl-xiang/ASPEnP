% we prefer the stable model with the maximal set inclusion with regard to the equvalence relation on desired entities
#preference(minac,less(cardinality)){activeo(X,Y,R,L), not eqo(X,Y,R,L) ; activev(X,T1,Y,T2,R), not eqv(X,T1,Y,T2,R)}. 

#optimize(minac).