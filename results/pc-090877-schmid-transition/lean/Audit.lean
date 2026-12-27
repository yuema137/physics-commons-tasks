import Schmid

/-! Axiom audit. Run `lake env lean Audit.lean`. Expected everywhere: propext, Classical.choice, Quot.sound only. -/

#print axioms Schmid.Cyc.cyclic_top
#print axioms Schmid.dominates_hfam
#print axioms Schmid.dominates_of_order
#print axioms Schmid.fourier_antitone
#print axioms Schmid.gas_compare
#print axioms Schmid.gas2_compare
#print axioms Schmid.half_lt_ringC_bound
#print axioms Schmid.Junction.fourier_path
#print axioms Schmid.Junction.integrable_num
#print axioms Schmid.Junction.Z_pos
#print axioms Schmid.logT_lower
#print axioms Schmid.moebius_chord
#print axioms Schmid.moebius_log
#print axioms Schmid.one_step
#print axioms Schmid.reparam_identity
#print axioms Schmid.ringC_hat_eq
#print axioms Schmid.ringC_hat_lower
#print axioms Schmid.ringC_hat_near
#print axioms Schmid.sL_mode
#print axioms Schmid.sR_mode
#print axioms Schmid.tent_psd
#print axioms Schmid.villain_dominates
#print axioms Schmid.ward_constant
#print axioms Schmid.ward_solution
#print axioms Schmid.ward_unique
#print axioms Schmid.ward_unique_charge_one
#print axioms Schmid.Mono.sos
#print axioms Schmid.gas_expansion
#print axioms Schmid.key_identity
#print axioms Schmid.hasSum_uu
#print axioms Schmid.parity_psd
#print axioms Schmid.Junction.norm_fourier_path
-- package 3 (kernel lemmas)
#print axioms Schmid.Kernel.far_bound
#print axioms Schmid.Kernel.smooth_cell_bound
#print axioms Schmid.Kernel.smooth_ring_bound
#print axioms Schmid.Kernel.ring_add_smooth_ge
#print axioms Schmid.Kernel.one_step_kernel
#print axioms Schmid.Kernel.sites_to_cells
#print axioms Schmid.Kernel.reparam_series
#print axioms Schmid.Kernel.series_norm_le
#print axioms Schmid.Kernel.exists_siteEquiv
#print axioms Schmid.Kernel.hilbert
#print axioms Schmid.Kernel.hilbert_bilin
#print axioms Schmid.Kernel.sum_ct_sq
#print axioms Schmid.Kernel.abel_one
#print axioms Schmid.Kernel.abel_two
#print axioms Schmid.Kernel.diff_kernel
#print axioms Schmid.Kernel.dLam_lip
#print axioms Schmid.Kernel.dSinc_lip
#print axioms Schmid.Kernel.hasDerivAt_logSinc
#print axioms Schmid.Kernel.sum_farW
#print axioms Schmid.Kernel.exp_logC

-- package 8 (reflection positivity, ultraviolet limit)
#print axioms Schmid.Lat.friction_mixture
#print axioms Schmid.Lat.crossM_action
#print axioms Schmid.Lat.crossM_inv_psd
#print axioms Schmid.Lat.crossM_cov
#print axioms Schmid.gaussian_rp
#print axioms Schmid.Lat.lattice_rp
#print axioms Schmid.Lat.lattice_antitone
#print axioms Schmid.cos_compare
#print axioms Schmid.wrap
#print axioms Schmid.Lat.exists_limit
#print axioms Schmid.Lat.lattice_sub
#print axioms Schmid.Lat.PK_eq
#print axioms Schmid.Lat.tendsto_PK
#print axioms Schmid.Lat.lemma_9_3
#print axioms Schmid.Lat.tendsto_rK
-- package 1 (charge gas of the junction)
#print axioms Schmid.pi_series
#print axioms Schmid.charge_rep
#print axioms Schmid.bes_series
#print axioms Schmid.Lat.expD_diag
#print axioms Schmid.Lat.Tests.gas_eq
#print axioms Schmid.Lat.Tests.gas2_eq
#print axioms Schmid.Lat.Tests.gas_limit
#print axioms Schmid.Lat.P_le
#print axioms Schmid.Lat.r_le
#print axioms Schmid.Lat.parts_one_two
-- D3 and T2 (pins and duality)
#print axioms Schmid.bes_dominates
#print axioms Schmid.poisson_gauss
#print axioms Schmid.PinSys.pins_lower
#print axioms Schmid.Wind.winding_lower
#print axioms Schmid.Lat.cm_bound
#print axioms Schmid.Lat.junction_lower
#print axioms Schmid.Lat.var_lower
-- B1 and B2 (Lemma 9.1)
#print axioms Schmid.Lat.energy_bound
#print axioms Schmid.Lat.junction_lower'
#print axioms Schmid.Lat.var_lower'
#print axioms Schmid.Disc.disc_ring
#print axioms Schmid.Disc.damped_form
#print axioms Schmid.Disc.h1_form
#print axioms Schmid.Disc.cov_upper

-- package 4 (scale iteration)
#print axioms Schmid.Scale.levels
#print axioms Schmid.Scale.prop_4_1
#print axioms Schmid.Scale.cor_4_3
#print axioms Schmid.Scale.hfam_self
#print axioms Schmid.Scale.dominates_villain
#print axioms Schmid.Scale.level_step
#print axioms Schmid.Scale.rg_step
#print axioms Schmid.Scale.rg_iter
#print axioms Schmid.Scale.cmp_eq
#print axioms Schmid.Scale.avg_compare
#print axioms Schmid.Scale.avg_drop
#print axioms Schmid.Scale.exists_block
-- package 5 (Theorems 5.1 and 6.1)
#print axioms Schmid.Scale.gas_psd
#print axioms Schmid.Scale.avg_lip
#print axioms Schmid.Scale.var_young
#print axioms Schmid.Scale.isTest_cumul
#print axioms Schmid.Scale.cost_mass
#print axioms Schmid.Scale.push_chain
#print axioms Schmid.Scale.chain_limit
#print axioms Schmid.Scale.transport
#print axioms Schmid.Scale.limit_state
#print axioms Schmid.Scale.smooth_maps
#print axioms Schmid.Scale.smooth_maps_trig
#print axioms Schmid.Scale.isKf_moebius
#print axioms Schmid.Scale.free_var_le
#print axioms Schmid.Scale.avg_continuity
#print axioms Schmid.Scale.limit_continuity

-- package 9 (Lemma 9.2, Theorem 9.4)
#print axioms Schmid.cell_ratio
#print axioms Schmid.cell_zero
#print axioms Schmid.Lat.exists_grid
#print axioms Schmid.Lat.drop_rest
#print axioms Schmid.Disc.test_lower
#print axioms Schmid.Disc.hypB
#print axioms Schmid.Disc.ratio
#print axioms Schmid.Disc.upper
#print axioms Schmid.Disc.superconducting
-- package 10 (Theorem 9.5) and the Main Theorem from Corollary 8.3
#print axioms Schmid.Disc.chain_form
#print axioms Schmid.Disc.vt_modes
#print axioms Schmid.Disc.dominates_villain
#print axioms Schmid.Disc.dual_small
#print axioms Schmid.Lat.pin_modes
#print axioms Schmid.Lat.free_side
#print axioms Schmid.Lat.dual_bound
#print axioms Schmid.Lat.resistive
#print axioms Schmid.main_of_freeze

-- package 6 (measure P_*, Lemma 6.2, Theorem 6.3, Section 7, Moebius lifts)
#print axioms Schmid.Scale.ring_measure
#print axioms Schmid.Scale.second_moment
#print axioms Schmid.Scale.modes_moment
#print axioms Schmid.Scale.expand
#print axioms Schmid.Scale.exists_limit
#print axioms Schmid.Scale.support
#print axioms Schmid.Scale.state_second
#print axioms Schmid.Scale.lim_avg
#print axioms Schmid.Scale.deriv_state
#print axioms Schmid.Scale.exp_form_gen
#print axioms Schmid.Scale.exp_form
#print axioms Schmid.Scale.lemma_6_2
#print axioms Schmid.Scale.ward_real
#print axioms Schmid.Scale.all_moments
#print axioms Schmid.Scale.ward_poly
#print axioms Schmid.Scale.charge_one
#print axioms Schmid.Scale.cor72
#print axioms Schmid.Scale.avg_l2
#print axioms Schmid.Scale.trig_dense
#print axioms Schmid.Scale.prop71
#print axioms Schmid.Scale.moebius_lift
#print axioms Schmid.Scale.moebius_invariance
#print axioms Schmid.Scale.state_exists
#print axioms Schmid.Scale.moments
#print axioms Schmid.Scale.ward
#print axioms Schmid.Scale.charge_one_const
#print axioms Schmid.Scale.constant_prob

-- package 7, item E1 (Lemma 8.1)
#print axioms Schmid.Scale.bc_series
#print axioms Schmid.Scale.bc_orth
#print axioms Schmid.Scale.bc_limit
#print axioms Schmid.Scale.char_inv
#print axioms Schmid.Scale.law_inv
#print axioms Schmid.Scale.energy_contract
#print axioms Schmid.Scale.Xm_tendsto
#print axioms Schmid.Scale.energy_dichotomy

-- package 7, items E2, E3 (Theorem 8.2, Corollary 8.3)
#print axioms Schmid.Scale.tilt_compare
#print axioms Schmid.Scale.exists_limit_along
#print axioms Schmid.Scale.mode_freeze
#print axioms Schmid.Scale.ring_freeze_of_dichotomy
#print axioms Schmid.main_of_dichotomy

#print axioms Schmid.main_theorem

-- package 9: free case, task (P), model with all modes
#print axioms Schmid.Free.weight_eq
#print axioms Schmid.Free.free_PK
#print axioms Schmid.Free.free_rK
#print axioms Schmid.Free.fails_free
#print axioms Schmid.Free.high_mode_K0
#print axioms Schmid.task_P
#print axioms Schmid.Lat.amp_indep
#print axioms Schmid.Lat.amp_gauss
#print axioms Schmid.Lat.xi_tendsto
#print axioms Schmid.Lat.xi_norm
#print axioms Schmid.Lat.fourier_xi
#print axioms Schmid.Lat.ZInf_pos
#print axioms Schmid.Lat.PK_tendsto_PInf
#print axioms Schmid.Lat.rK_tendsto_rInf
#print axioms Schmid.r_eq_rInf
#print axioms Schmid.main_theorem_path
#print axioms Schmid.task_P_path
