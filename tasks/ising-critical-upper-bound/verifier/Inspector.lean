import Lean
open Lean

-- No imported extension metadata or user command elaboration is trusted.
partial def dependencies (env : Environment) (pending : List Name)
    (seen : NameSet := {}) (axs : NameSet := {}) : Except String (NameSet × NameSet) := do
  match pending with
  | [] => return (seen, axs)
  | n :: rest =>
    if seen.contains n then return ← dependencies env rest seen axs
    let seen := seen.insert n
    let some info := env.checked.get.find? n | throw s!"unknown dependency {n}"
    let mut deps := info.type.getUsedConstants.toList
    let mut axs := axs
    match info with
    | .axiomInfo _ => axs := axs.insert n
    | .defnInfo v => deps := v.value.getUsedConstants.toList ++ deps
    | .thmInfo v => deps := v.value.getUsedConstants.toList ++ deps
    | .opaqueInfo v => deps := v.value.getUsedConstants.toList ++ deps
    | .inductInfo v => deps := v.ctors ++ deps
    | _ => pure ()
    dependencies env (deps ++ rest) seen axs

def main (args : List String) : IO UInt32 := do
  let q := (args.headD "6").toNat!
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Challenge}, {module := `Solution}] {} 0 #[] false false
  let expected := mkApp (mkConst `IsingUpperBound.NoCounterexampleBelow) (mkNatLit q)
  let checked := env.addDeclCore 10000000 10000 (.thmDecl {
      name := `trustedMinimumBoundaryInspection
      levelParams := []
      type := expected
      value := mkConst `submittedProof }) none true
  match checked with
  | .error _ =>
    IO.println "rejected: kernel target mismatch"
    return 1
  | .ok checked =>
    match dependencies checked [`trustedMinimumBoundaryInspection] with
    | .error e => IO.println s!"rejected: {e}"; return 1
    | .ok (seen, axs) =>
      let forbidden := axs.toArray.filter fun n => !([`propext, `Classical.choice, `Quot.sound].contains n)
      if !forbidden.isEmpty then
        IO.println s!"rejected: forbidden axioms {forbidden}"
        return 1
      IO.println <| Json.compress <| Json.mkObj [("target_checked", Json.bool true), ("imported_extensions", Json.bool false), ("q0", toJson q), ("dependency_count", toJson seen.size), ("axioms", toJson (axs.toArray.map toString))]
      return 0
