(* Exact finite exhibits and a conditional geometric supply-cost model.
   No result here is an asymptotic lower-bound certificate. *)
ClearAll[boundary, profile, cutRanks, supplyCost];
boundary[edges_, s_] := Count[edges, {u_, v_} /; Xor[MemberQ[s, u], MemberQ[s, v]]];
profile[n_, edges_] := Table[Min[boundary[edges, #] & /@ Subsets[Range[n], {k}]], {k, Floor[n/2]}];
path = Table[{i, i+1}, {i, 6}];
tree = Table[{Floor[i/2], i}, {i, 2, 7}];
grid = Join[Flatten[Table[{3(i-1)+j, 3(i-1)+j+1}, {i, 3}, {j, 2}], 1],
  Flatten[Table[{3(i-1)+j, 3i+j}, {i, 2}, {j, 3}], 1]];
profiles = {profile[7,path],profile[7,tree],profile[9,grid]};
cutRanks[t_] := {MatrixRank[ArrayReshape[t,{2,8}]],
 MatrixRank[ArrayReshape[Transpose[t,{3,1,2,4}],{4,4}]],
 MatrixRank[ArrayReshape[Transpose[t,{2,3,4,1}],{2,8}]]};
a = Table[Boole[i==1 && j==1 && k==l],{i,2},{j,2},{k,2},{l,2}];
b = Table[Boole[l==1 && j==2 && k==i],{i,2},{j,2},{k,2},{l,2}];
ranks = cutRanks /@ {a,b,a+b};
supplyCost[x_,r_] := 2+2 Sqrt[1-Sqrt[2] x+x^2]+Log[2,r] x;
minima = Table[Minimize[{supplyCost[x,r],0<=x<=1},x],{r,{1,2,4}}];
Print["profiles = ",profiles];
Print["cut ranks = ",ranks];
Print["minima = ",N[minima,8]];
If[profiles =!= {{1,1,1},{1,2,1},{2,3,3,4}} ||
 ranks =!= {{1,2,2},{2,2,1},{2,3,2}} ||
 Max[Abs[N[First /@ minima]-{3.414213562373095,3.931851652578137,4.}]]>10^-10,Exit[1]];
Print["PASS: F379 geometry exhibits"];
