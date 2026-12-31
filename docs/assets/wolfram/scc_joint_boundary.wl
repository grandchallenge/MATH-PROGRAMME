(* Exact joint distributions; not a general circuit complexity bound. *)
Module[{xs,qs,labels,counts,chars,inverse},
 xs=Tuples[{0,1},4];
 qs={Function[v,{v[[1]] v[[2]],v[[1]] v[[3]]}],
     Function[v,{v[[1]] v[[2]],v[[3]] v[[4]]}]};
 labels=Tuples[{0,1},2];
 counts=Table[Count[q /@ xs,l],{q,qs},{l,labels}];
 chars=Table[Total[(-1)^(l.#)& /@ (q /@ xs)],{q,qs},{l,labels}];
 inverse=Table[Sum[(-1)^(labels[[j]].labels[[i]]) chars[[k,j]],{j,4}]/4,{k,2},{i,4}];
 Print[counts]; Print[chars]; Print[inverse];
 If[counts =!= {{10,2,2,2},{9,3,3,1}} || inverse =!= counts,Exit[1]];
 Print["PASS: exact joint response exhibits"]
]
