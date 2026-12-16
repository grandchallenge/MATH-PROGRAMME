(* Reproduce finite examples; no general source theorem proof. *)
ranks[d_] := Module[{a,b},
 a=Array[Boole[#1==#2==#3]&, {d,d,d}];
 b=Array[Boole[(#1==1&&#2==#3&&#2>1)||(#2==1&&#1==#3&&#1>1)||(#3==1&&#1==#2&&#1>1)]&, {d,d,d}];
 Table[Table[MatrixRank[ArrayReshape[Transpose[t,RotateLeft[Range[3],i]],{d,d^2}]],{i,0,2}],{t,{a,b}}]];
groups={Table[{i,0},{i,0,7}],Table[{0,i},{i,0,7}],Table[{i,i},{i,0,7}]};
<|"Ranks d=2..8"->Table[{d,ranks[d]},{d,2,8}],
 "Triangle prices"->{1,3/2,3},
 "Exact separation"->(255^2 3^3<256^3),
 "Upper bound"->N[Log[2,255]+3/2 Log[2,3],12],
 "Coordinate image sizes"->Table[{Length[Union[g[[All,1]]]],Length[Union[g[[All,2]]]],Length[Union[g]]},{g,groups}],
 "Deficit ratios"->Table[2/(1+2^-m),{m,0,12}]|>
