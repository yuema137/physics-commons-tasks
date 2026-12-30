import Mathlib
namespace P4

def c (p : ℚ) := (1-p^2)/(1+p^2)
def s (p : ℚ) := 2*p/(1+p^2)
def sub (p q : ℚ) := (p-q)/(1+p*q)
def lo : ℚ := 9/15.29564
def hi : ℚ := 9/15.29563
def u : ℚ := 0.185
def v : ℚ := 0.174
def w : ℚ := 0.165
def S : ℚ := sub hi v
def M : ℚ := sub hi u
def J : ℚ := sub (5/9) w
def L : ℚ := 2.05912
def d (p l : ℚ) := s p/(l-c p)
def vis (p l a b r : ℚ) : Prop :=
  0 < s p ∧ s p ≤ 9/25 ∧ 9/25 < c b ∧
  s a/c a < d p l ∧ r < l*c b-1-c a*c b+s a*s b
def turn (g p l e : ℚ) : Prop :=
  let z := sub (sub g p) p
  let t := d p l
  0 < z ∧ z < 1 ∧ 0 ≤ e ∧ t*e < 1 ∧
    8/1000 < s z/c z - (t+e)/(1-t*e)

theorem windows :
    (10.29563:ℚ)^2 < 106 ∧ 106 < (10.29564:ℚ)^2 ∧
    J < sub lo u ∧ M < 0.37 ∧ S < 0.38 ∧
    d v L < 0.303 ∧ 0.303 < s w/c w ∧ d u 2 < s u/c u ∧
    0 < L-c J-c M := by
  norm_num [d,lo,hi,M,S,J,u,v,w,L,sub,c,s]

theorem visibility :
    vis u 2 0.163 S 0.0004 ∧ vis w L 0.141 M 0.018 ∧
    vis v L 0.141 M 0.018 := by
  norm_num [vis,d,hi,M,S,u,v,w,L,sub,c,s]

theorem turning :
    turn lo u 2 0 ∧ turn lo v L 0 ∧
    turn (5/9) w L ((s M-s J)/(L-c J-c M)) := by
  norm_num [turn,d,lo,hi,M,J,u,v,w,L,sub,c,s]

theorem returning {l cp sp ca sa δ : ℝ}
    (hl : 1 ≤ l-cp) (ha : 0 < ca) (hδ : 0 < δ)
    (angle : sa/ca = sp/(l-cp)-δ) :
    0 < ca*δ ∧ ca*δ ≤ sa*cp+ca*sp-l*sa := by
  have hp : 0 < l-cp := by linarith
  field_simp at angle
  exact ⟨by positivity, by nlinarith [mul_le_mul_of_nonneg_left hl (mul_pos ha hδ).le]⟩

theorem exterior :
    5*s 0.38 < 4 ∧ 6 < 10-5*(c u-s u/2) ∧
    4*(9*s 0.37-5*c 0.37) < 10.29563 ∧
    (5:ℚ)^2*(5/4) < (5.75:ℚ)^2 := by
  norm_num [u,c,s]

#print axioms windows
#print axioms visibility
#print axioms turning
#print axioms returning
#print axioms exterior
end P4
