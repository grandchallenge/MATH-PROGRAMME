(* Replay with wolframscript -file reach_collision_exhibit.wl.
   Exact finite checks for the reader's normalized Gaussian contact example.
   The interval checks use the endpoints shown on the reader's number lines. *)
ClearAll[width, separation, x, inverseWidth, positiveWidths, gaussian, normalized, contactRows,
  expectedRows, cases, overlapChecks, success];

gaussian[w_, z_] := Exp[-z^2/(2 w^2)]/(Sqrt[2 Pi] w);
normalized = FullSimplify[Sqrt[2 Pi] width gaussian[width, separation],
  Assumptions -> width > 0 && Element[separation, Reals]];
positiveWidths = {1/10, 1/100, 1/1000};
contactRows = ({#, #, 1/#, # (1/#)} &) /@ positiveWidths;
expectedRows = {{1/10, 1/10, 10, 1}, {1/100, 1/100, 100, 1},
  {1/1000, 1/1000, 1000, 1}};
cases = {
  normalized /. separation -> 0,
  Limit[normalized /. {separation -> 1, width -> 1/inverseWidth}, inverseWidth -> Infinity],
  FullSimplify[normalized /. separation -> width, Assumptions -> width > 0]
};
overlapChecks = {
  Reduce[-2 < x < -1 && 1 < x < 2, x, Reals] === False,
  Reduce[Xor[-2 < x < 1 && -1 < x < 2, -1 < x < 1], x, Reals] === False
};
success = contactRows === expectedRows && cases === {1, 0, Exp[-1/2]} &&
  And @@ overlapChecks;
Print[InputForm[<|"normalized" -> normalized, "contactRows" -> contactRows,
  "separationCases" -> cases, "intervalChecks" -> overlapChecks,
  "passed" -> success|>]];
If[!TrueQ[success], Exit[1]];
