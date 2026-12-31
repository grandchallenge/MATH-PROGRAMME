(* Exact rank calculation for a path of independent banks and shared bits.
   Abstract raw-form model: one private direction per bank is sufficient. *)
Module[{l=32,e,p,rank,cuts,global},
 e=IdentityMatrix[65];
 p=Table[{e[[i]],e[[i+1]],e[[33+i]]},{i,l}];
 rank[a_]:=If[a=={},0,MatrixRank[a,Modulus->2]];
 cuts=Table[rank[Join@@Take[p,i]]+rank[Join@@Drop[p,i]]-rank[Join@@p],{i,1,l-1}];
 global=Table[rank[p[[i]]]+rank[Join@@Delete[p,i]]-rank[Join@@p],{i,l}];
 Print["local raw cuts: ",Tally[cuts]];
 Print["global shared coordinate rank: ",rank[e[[2;;l]]]];
 Print["adjacent live width=",Max[cuts]+1,"; skip live width=",Max[cuts]+2];
 Print["global conditions=",2^(l-1),"; local adjacent states <= ",2^(Max[cuts]+1)];
 If[cuts==ConstantArray[1,31]&&global==Join[{1},ConstantArray[2,30],{1}],
 Print["PASS: exact local raw interface exhibits"],Exit[1]]
]
