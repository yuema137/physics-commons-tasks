import Challenge
import Mathlib.Tactic.NormNum
namespace IsingUpperBound

def squareRotationFn (d : Dart 2) : Dart 2 :=
  if d.1 = 0 then (1, d.2) else (0, !d.2)
def squareRotationInv (d : Dart 2) : Dart 2 :=
  if d.1 = 1 then (0, d.2) else (1, !d.2)
def squareRotation : Equiv.Perm (Dart 2) where
  toFun := squareRotationFn
  invFun := squareRotationInv
  left_inv := by decide
  right_inv := by decide

def square : Network 1 2 where
  root := 0
  src := fun _ => 0
  dst := fun _ => 0
  shift := fun e => if e = 0 then (1, 0) else (0, 1)
  rotation := squareRotation
  faces := [[(0,false), (1,false), (0,true), (1,true)]]

theorem square_simple : SimpleCover square := by
  unfold SimpleCover
  decide

theorem square_connected : ConnectedCover square := by
  refine ⟨fun _ => 0, ?_, (fun e => if e = 0 then 1 else 0),
    (fun e => if e = 1 then 1 else 0), ?_, ?_⟩
  · intro v
    have hv : v = 0 := Subsingleton.elim _ _
    subst v
    exact Relation.ReflTransGen.refl
  · norm_num [square, Fin.sum_univ_two]
  · norm_num [square, Fin.sum_univ_two]

theorem square_rotation_orbits (d e : Dart 2) : ∃ k : ℕ, (square.rotation^[k]) d = e := by
  have h : ∀ d e : Dart 2, ∃ k : Fin 4, (square.rotation^[k.val]) d = e := by decide
  obtain ⟨k, hk⟩ := h d e
  exact ⟨k.val, hk⟩

theorem square_admissible : Admissible square 12 := by
  refine ⟨square_simple, square_connected, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · decide
  · intro d e _
    exact square_rotation_orbits d e
  · decide
  · decide
  · simp only [square, List.mem_singleton]
    intro f hf
    subst f
    unfold IsFace
    decide
  · decide
  · decide

end IsingUpperBound
