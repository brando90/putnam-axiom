import Mathlib

namespace PA

-- @@core

/-- Points in 3-dimensional Euclidean space ℝ³. -/
abbrev Point3 := Fin 3 → ℝ

/-- Standard Euclidean inner product on ℝ³. -/
noncomputable def dot3 (u v : Point3) : ℝ :=
  u 0 * v 0 + u 1 * v 1 + u 2 * v 2

/-- Standard Euclidean distance on ℝ³. -/
noncomputable def dist3 (p q : Point3) : ℝ :=
  Real.sqrt (dot3 (p - q) (p - q))

/-- A cube in ℝ³, given by an anchor vertex, positive edge length, and three orthonormal edge
directions. -/
structure Cube where
  origin : Point3
  side : ℝ
  side_pos : 0 < side
  axis : Fin 3 → Point3
  axis_orthonormal : ∀ i j : Fin 3, dot3 (axis i) (axis j) = if i = j then 1 else 0

/-- The eight vertices of a cube `C`. -/
def Cube.vertices (C : Cube) : Set Point3 :=
  {p | ∃ c : Fin 3 → ℝ, (∀ i : Fin 3, c i = 0 ∨ c i = 1) ∧
    p = C.origin + (c 0 * C.side) • C.axis 0 + (c 1 * C.side) • C.axis 1 +
      (c 2 * C.side) • C.axis 2}

/-- Two points form an edge of the cube `C` when both are vertices of `C` at distance `C.side`. -/
def Cube.IsEdge (C : Cube) (p q : Point3) : Prop :=
  p ∈ C.vertices ∧ q ∈ C.vertices ∧ dist3 p q = C.side

/-- A marking `Φ : ℂ → Point3` of a plane in ℝ³ by complex numbers (an isometric affine embedding
of the Gaussian plane into ℝ³). -/
def IsGaussianPlaneMarking (Φ : ℂ → Point3) : Prop :=
  ∃ (origin u₁ u₂ : Point3),
    dot3 u₁ u₁ = 1 ∧ dot3 u₂ u₂ = 1 ∧ dot3 u₁ u₂ = 0 ∧
    ∀ z : ℂ, Φ z = origin + z.re • u₁ + z.im • u₂

/-- The orthogonal projection of `p` onto the marked plane `Set.range Φ` falls on the point marked
with `z`. -/
def ProjectsOrthogonallyTo (Φ : ℂ → Point3) (p : Point3) (z : ℂ) : Prop :=
  ∀ w : ℂ, dot3 (p - Φ z) (Φ w - Φ z) = 0

noncomputable abbrev answer : ℂ := 0

theorem statement
    (C : Cube)
    (V V₁ V₂ V₃ : Point3)
    (Φ : ℂ → Point3)
    (z₁ z₂ z₃ : ℂ)
    (h_distinct : V ≠ V₁ ∧ V ≠ V₂ ∧ V ≠ V₃ ∧ V₁ ≠ V₂ ∧ V₁ ≠ V₃ ∧ V₂ ≠ V₃)
    (hE₁ : C.IsEdge V V₁)
    (hE₂ : C.IsEdge V V₂)
    (hE₃ : C.IsEdge V V₃)
    (hΦ : IsGaussianPlaneMarking Φ)
    (hP : ProjectsOrthogonallyTo Φ V 0)
    (hP₁ : ProjectsOrthogonallyTo Φ V₁ z₁)
    (hP₂ : ProjectsOrthogonallyTo Φ V₂ z₂)
    (hP₃ : ProjectsOrthogonallyTo Φ V₃ z₃) :
    z₁ ^ 2 + z₂ ^ 2 + z₃ ^ 2 = answer := by
  sorry

-- @@nonvac

private theorem val_0 : (0 : Fin 3).val = 0 := rfl
private theorem val_1 : (1 : Fin 3).val = 1 := rfl
private theorem val_2 : (2 : Fin 3).val = 2 := rfl

private theorem fin3_eq (i : Fin 3) : i = 0 ∨ i = 1 ∨ i = 2 := by
  rcases i with ⟨_ | _ | _ | n, h⟩
  · left; exact Fin.ext rfl
  · right; left; exact Fin.ext rfl
  · right; right; exact Fin.ext rfl
  · omega

private theorem ne_01 : (0 : Fin 3) ≠ 1 := by
  intro h; have h' := congrArg Fin.val h; norm_num [val_0, val_1] at h'

private theorem ne_02 : (0 : Fin 3) ≠ 2 := by
  intro h; have h' := congrArg Fin.val h; norm_num [val_0, val_2] at h'

private theorem ne_10 : (1 : Fin 3) ≠ 0 := ne_01.symm

private theorem ne_12 : (1 : Fin 3) ≠ 2 := by
  intro h; have h' := congrArg Fin.val h; norm_num [val_1, val_2] at h'

private theorem ne_20 : (2 : Fin 3) ≠ 0 := ne_02.symm

private theorem ne_21 : (2 : Fin 3) ≠ 1 := ne_12.symm

private noncomputable def nvO : Point3 := fun _ => 0
private noncomputable def nvE0 : Point3 := fun i => if i.val = 0 then 1 else 0
private noncomputable def nvE1 : Point3 := fun i => if i.val = 1 then 1 else 0
private noncomputable def nvE2 : Point3 := fun i => if i.val = 2 then 1 else 0

private noncomputable def nvAxis (k : Fin 3) : Point3 :=
  if k.val = 0 then nvE0 else if k.val = 1 then nvE1 else nvE2

private theorem nvAxis_orthonormal :
    ∀ i j : Fin 3, dot3 (nvAxis i) (nvAxis j) = if i = j then 1 else 0 := by
  intro i j
  rcases fin3_eq i with rfl | rfl | rfl <;>
    rcases fin3_eq j with rfl | rfl | rfl <;>
    simp [nvAxis, dot3, nvE0, nvE1, nvE2, val_0, val_1, val_2,
      ne_01, ne_02, ne_10, ne_12, ne_20, ne_21] <;>
    norm_num

private noncomputable def nvCube : Cube where
  origin := nvO
  side := 1
  side_pos := by norm_num
  axis := nvAxis
  axis_orthonormal := nvAxis_orthonormal

private theorem nvO_mem : nvO ∈ nvCube.vertices := by
  refine ⟨nvO, ?_, ?_⟩
  · intro i; left; rfl
  · funext i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvCube, nvO, nvAxis, nvE0, nvE1, nvE2, val_0, val_1, val_2] <;>
      norm_num

private theorem nvE0_mem : nvE0 ∈ nvCube.vertices := by
  refine ⟨nvE0, ?_, ?_⟩
  · intro i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvE0, val_0, val_1, val_2] <;>
      norm_num
  · funext i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvCube, nvO, nvAxis, nvE0, nvE1, nvE2, val_0, val_1, val_2] <;>
      norm_num

private theorem nvE1_mem : nvE1 ∈ nvCube.vertices := by
  refine ⟨nvE1, ?_, ?_⟩
  · intro i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvE1, val_0, val_1, val_2] <;>
      norm_num
  · funext i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvCube, nvO, nvAxis, nvE0, nvE1, nvE2, val_0, val_1, val_2] <;>
      norm_num

private theorem nvE2_mem : nvE2 ∈ nvCube.vertices := by
  refine ⟨nvE2, ?_, ?_⟩
  · intro i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvE2, val_0, val_1, val_2] <;>
      norm_num
  · funext i
    rcases fin3_eq i with rfl | rfl | rfl <;>
      simp [nvCube, nvO, nvAxis, nvE0, nvE1, nvE2, val_0, val_1, val_2] <;>
      norm_num

private theorem nvEdge0 : nvCube.IsEdge nvO nvE0 := by
  refine ⟨nvO_mem, nvE0_mem, ?_⟩
  have hsq : dot3 (nvO - nvE0) (nvO - nvE0) = 1 := by
    simp [dot3, nvO, nvE0, val_0, val_1, val_2] <;> norm_num
  simp [dist3, nvCube, hsq]

private theorem nvEdge1 : nvCube.IsEdge nvO nvE1 := by
  refine ⟨nvO_mem, nvE1_mem, ?_⟩
  have hsq : dot3 (nvO - nvE1) (nvO - nvE1) = 1 := by
    simp [dot3, nvO, nvE1, val_0, val_1, val_2] <;> norm_num
  simp [dist3, nvCube, hsq]

private theorem nvEdge2 : nvCube.IsEdge nvO nvE2 := by
  refine ⟨nvO_mem, nvE2_mem, ?_⟩
  have hsq : dot3 (nvO - nvE2) (nvO - nvE2) = 1 := by
    simp [dot3, nvO, nvE2, val_0, val_1, val_2] <;> norm_num
  simp [dist3, nvCube, hsq]

private noncomputable def nvPhi (z : ℂ) : Point3 :=
  nvO + z.re • nvE0 + z.im • nvE1

theorem nonvacuity :
    ∃ (C : Cube) (V V₁ V₂ V₃ : Point3) (Φ : ℂ → Point3) (z₁ z₂ z₃ : ℂ),
      (V ≠ V₁ ∧ V ≠ V₂ ∧ V ≠ V₃ ∧ V₁ ≠ V₂ ∧ V₁ ≠ V₃ ∧ V₂ ≠ V₃) ∧
      C.IsEdge V V₁ ∧
      C.IsEdge V V₂ ∧
      C.IsEdge V V₃ ∧
      IsGaussianPlaneMarking Φ ∧
      ProjectsOrthogonallyTo Φ V 0 ∧
      ProjectsOrthogonallyTo Φ V₁ z₁ ∧
      ProjectsOrthogonallyTo Φ V₂ z₂ ∧
      ProjectsOrthogonallyTo Φ V₃ z₃ := by
  refine ⟨nvCube, nvO, nvE0, nvE1, nvE2, nvPhi, 1, Complex.I, 0, ?_,
    nvEdge0, nvEdge1, nvEdge2, ?_, ?_, ?_, ?_, ?_⟩
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro h; have h' := congrFun h 0; simp [nvO, nvE0, val_0] at h' <;> norm_num at h'
    · intro h; have h' := congrFun h 1; simp [nvO, nvE1, val_1] at h' <;> norm_num at h'
    · intro h; have h' := congrFun h 2; simp [nvO, nvE2, val_2] at h' <;> norm_num at h'
    · intro h; have h' := congrFun h 0; simp [nvE0, nvE1, val_0] at h' <;> norm_num at h'
    · intro h; have h' := congrFun h 0; simp [nvE0, nvE2, val_0] at h' <;> norm_num at h'
    · intro h; have h' := congrFun h 1; simp [nvE1, nvE2, val_1] at h' <;> norm_num at h'
  · refine ⟨nvO, nvE0, nvE1, ?_, ?_, ?_, fun _ => rfl⟩
    · simp [dot3, nvE0, val_0, val_1, val_2] <;> norm_num
    · simp [dot3, nvE1, val_0, val_1, val_2] <;> norm_num
    · simp [dot3, nvE0, nvE1, val_0, val_1, val_2] <;> norm_num
  · unfold ProjectsOrthogonallyTo
    intro w
    simp [dot3, nvPhi, nvO, nvE0, nvE1, val_0, val_1, val_2] <;> ring
  · unfold ProjectsOrthogonallyTo
    intro w
    simp [dot3, nvPhi, nvO, nvE0, nvE1, val_0, val_1, val_2] <;> ring
  · unfold ProjectsOrthogonallyTo
    intro w
    simp [dot3, nvPhi, nvO, nvE0, nvE1, val_0, val_1, val_2] <;> ring
  · unfold ProjectsOrthogonallyTo
    intro w
    simp [dot3, nvPhi, nvO, nvE0, nvE1, nvE2, val_0, val_1, val_2] <;> ring

end PA
