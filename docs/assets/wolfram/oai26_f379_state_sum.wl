(* Exact finite teaching fixture, not an asymptotic lower-bound certificate.
   Run: wolframscript -file oai26_f379_state_sum.wl
   Axes are left endpoint, two middle indices, right endpoint. *)
Module[{t, left, middle, right, result},
 t = Table[Boole[i == j && k == l], {i, 2}, {j, 2}, {k, 2}, {l, 2}];
 left = ArrayReshape[t, {2, 8}];
 right = ArrayReshape[Transpose[t, {2, 3, 4, 1}], {2, 8}];
 middle = ArrayReshape[Transpose[t, {3, 1, 2, 4}], {4, 4}];
 result = {MatrixRank[left], MatrixRank[middle], MatrixRank[right], Total[Flatten[t]]};
 Print["{left rank, middle rank, right rank, nonzero coefficients} = ", result];
 If[result =!= {2, 4, 2, 4}, Exit[1]];
 Print["PASS: exact q=2 path fixture"]
]
