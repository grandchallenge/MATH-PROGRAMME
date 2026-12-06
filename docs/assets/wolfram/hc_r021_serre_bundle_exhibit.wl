(* HC-R021-L018 arithmetic exhibit, exact integers/rationals only.
   This checks two cohomological coefficients, not geometric existence,
   mixed Hochschild vanishing, or a Hodge theorem.
   Source: https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_CONSTRUCTION.md *)
Module[{t=47,q0=1,ell=20,k,q,n5=4,n6=37,n7=80,s,r,terms},
 k=6(t+q0 ell^2);
 q=36 q0 ell^2;
 s=5 n5+6 n6+7 n7;
 terms={n5 5(k-5),n6 6(k-6),n7 7(k-7)};
 r=Total[terms];
 {k,q,2k,1+n5+n6+n7,s,r,
  2k t-12+r==k^2/3,
  2k-12t==q/3,
  7n7-5n5==12t-24}
]
(* Expected: {2682,14400,5364,122,802,2145612,True,True,True} *)
