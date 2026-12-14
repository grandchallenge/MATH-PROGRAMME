(* Finite exact response tables and planar mean-width identities.
   Not a replay of the Euclidean spectral-flat existence theorem. *)
ClearAll[response, affineQ, width, t, z];
response[v_] := Table[Boole[v[[i]]==j],{i,Length[v]},{j,0,3}];
affineQ[v_] := (BitXor@@v)==0;
maps = Tuples[Range[0,3],4];
ranks = MatrixRank[response[#]]& /@ maps;
ar = Pick[ranks,affineQ /@ maps,True];
nr = Pick[ranks,affineQ /@ maps,False];
census = {Tally[Sort[ranks]],Tally[Sort[ar]],Tally[Sort[nr]]};
width = Integrate[Abs[Cos[t]],{t,0,Pi}]/2;
triangle = Total[{3,4,5}]/2;
increment = Sqrt[4+z^2]-2;
Print["response rank census (all, affine, nonaffine) = ",census];
Print["segment normalization = ",width,"; triangle width = ",triangle];
Print["segment plus point price increment = ",increment];
Print["cut average counterexample: ",{2 Sqrt[2],3}];
If[census =!= {{{1,4},{2,84},{3,144},{4,24}},{{1,4},{2,36},{4,24}},{{2,48},{3,144}}} ||
 width =!= 1 || triangle =!= 6 || !TrueQ[3>2 Sqrt[2]],Exit[1]];
Print["PASS: geometry of information exhibits"];
