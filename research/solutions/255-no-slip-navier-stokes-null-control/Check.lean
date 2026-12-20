import Solution

#check @YuiClosed.P
#print YuiClosed.P
#print axioms AuditBExport.P
#print axioms YuiBasis.B100
#print axioms YuiBasis.B101
#print axioms YuiBasis.B102
#print axioms YuiBasis.B103
#print axioms YuiClosed.P

example (O om : Set NSX) (T : ℝ) (a0 : NSL2 O NSX)
    (h : nsDomain O ∧ nsControl om O ∧ 0 < T ∧ a0 ∈ nsH O) :
    ∃ (f U : NSForce) (a : ℝ → NSL2 O NSX) (g : ℝ → NSGradData O NSX),
      nsForceOn T O om f ∧ nsLH O T a0 f U a g ∧ a T = 0 :=
  YuiClosed.P O om T a0 h
