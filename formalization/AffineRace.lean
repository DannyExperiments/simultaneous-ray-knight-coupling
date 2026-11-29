import Std

namespace AffineRace

/-- Difference between two affine costs after a positive displacement.
    The parameters may be understood in a common integral scale. -/
def cost (intercept slope t : Int) : Int :=
  intercept + slope * t

theorem tied_smaller_slope_wins
    (a b m n t δ : Int) (tie : cost a m t = cost b n t)
    (slope : m < n) (positive : 0 < δ) :
    cost a m (t + δ) < cost b n (t + δ) := by
  have h := Int.mul_lt_mul_of_pos_right slope positive
  unfold cost at *
  rw [Int.mul_add, Int.mul_add]
  omega

theorem tied_equal_slope_identical
    (a b m n t : Int) (tie : cost a m t = cost b n t)
    (slope : m = n) (u : Int) :
    cost a m u = cost b n u := by
  subst n
  unfold cost at *
  have h : a = b := by omega
  rw [h]

/-- Cancelling the conserved quantity is independent of the chosen sign. -/
theorem signed_square_invariant (r h l value : Int)
    (radius : r * r = h * h + 2 * l)
    (sign : value = r ∨ value = -r) :
    value * value - 2 * l = h * h := by
  rcases sign with sign | sign
  · subst value
    omega
  · subst value
    rw [Int.neg_mul_neg]
    omega

#print axioms tied_smaller_slope_wins
#print axioms tied_equal_slope_identical
#print axioms signed_square_invariant

end AffineRace
