Module[{p={{1,1,0},{0,0,1}},v={2,-3,1},w={0,-1,1},q,t,n,k},
{p.v,p.w,NullSpace[p],Det[Append[p,{1,0,0}]],Reduce[1/n<1/4&&n>0,n,Integers],
FullSimplify[{1-(n+1)==-n,n+Abs[-n]==2 n},Assumptions->n>0],
Reduce[2 (2 k+1)==0,k,Integers],{0+0,Mod[1+1,2]},
Table[{n,Total[Append[ConstantArray[1,n],-n]],Total[Abs[Append[ConstantArray[1,n],-n]]]},{n,1,4}]}]
