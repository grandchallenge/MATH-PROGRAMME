(* Exact pedagogical examples only. No RH verification. *)
ClearAll[defect, missing, bound, t, dim];
defect[q_] := Length[q] Tr[q.q]/Tr[q]^2 - 1;
missing[q_] := 1 - MatrixRank[q]/Length[q];
bound[q_] := defect[q]/(1+defect[q]);
redundant = DiagonalMatrix[{2,2,0,0}];
balanced = IdentityMatrix[4];
checks = {
  defect[redundant] == 1,
  missing[redundant] == 1/2,
  missing[redundant] == bound[redundant],
  defect[balanced] == 0,
  missing[balanced] == bound[balanced] == 0,
  And @@ Table[With[{q=DiagonalMatrix[Join[{0},ConstantArray[n/(n-1),n-1]]]},
    defect[q] == 1/(n-1) && missing[q] == 1/n && missing[q] == bound[q]],
    {n,2,32}],
  FullSimplify[Min[4-3t,t] == t, 0<t<1],
  FullSimplify[Det[DiagonalMatrix[{4-3t,t,t,t}]] > 0, 0<t<1]
};
Print[checks];
If[And @@ checks, Print["PASS: exact finite coverage examples"], Exit[1]];
(* Expected: eight True values. Finite regression is not an asymptotic proof. *)
