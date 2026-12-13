import FourRows.Full
import FourRows.Joint

/-!
# A simultaneous algebraic independence theorem

The argument of Γ ranges over the original CRT table, without a rank
condition. The left summands use zero-based indices: ζ(3), ζ(5), ... and
β(2), β(4), ... . On the right, every prime appears once and the last
`none` coordinate is π.
-/

namespace FourRows

/-- No finite nonzero polynomial over the complex algebraic numbers
vanishes on this family. -/
theorem joint_independence :
    AlgebraicIndependent (algebraicClosure ℚ ℂ)
      (Sum.elim
        (Sum.elim (fun n : ℕ => riemannZeta (2 * n + 3))
          (fun n : ℕ => ∑' r : ℕ, (-1 : ℂ) ^ r / (2 * r + 1) ^ (2 * n + 2)))
        (Sum.elim (fun p : Nat.Primes => (Real.log (p.val : ℝ) : ℂ))
          (fun i : Option CRT.Offered =>
            i.elim (Real.pi : ℂ) (fun j => Complex.Gamma (j.val.x : ℂ))))) :=
  original_iff.mpr CRT.all_pass

end FourRows
