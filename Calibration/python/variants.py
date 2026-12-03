"""Pure-python PUPPI parameter-variant grid, kept free of any CMSSW/FWCore
import so the analysis scripts (which don't need or want a full CMSSW
environment just to read this dict) can import it cheaply.

scoutingPuppiCalibration_cff.py imports DEFAULT_VARIANTS from here and turns
each entry into a puppi.clone() + _applyVariantParams(...) call; see that
module for how each key is interpreted. "puppiL1RhoScale" (any variant) sets
the rho scale of the variant's own PUPPI L1FastJet JEC, by default
production's SCOUTING_PUPPI_L1_RHO_SCALE.

Variants dropped from the grid over time (the v15-style charged-candidate
protections, the flat and eta-calibrated MedEtaSF tunes with PtMaxCharged 35,
ptMax4Slope03, ptMax4PUTier10, ...) are documented with their results in the
git history of this file and in crab/submit_scoutingPuppiCalib.py.
"""

DEFAULT_VARIANTS = {
    # Stock PUPPI parameters on the online vertex association: the
    # un-recalibrated baseline for comparisons.
    "nominal": {"puppiL1RhoScale": 0.65},
    # The production tune (customizeForScoutingAK4PuppiJets): track-matched
    # vertex association, 5-bin |eta| MedEtaSF profile (derive_eta_calibration.py;
    # the two bins above |eta| 1.5 clamped to the fake-rate-validated 0.35),
    # neutral pT floor slope 0.015, the PU-tier rescue, and unassociated charged
    # candidates kept as LV above 4 GeV. The 4 GeV come from the purity of the
    # bucket left unassociated after the dz scan, against the offline PF
    # candidate of the same track (v18 QCD + HH->bbtautau): P(LV) ~0.58 at
    # 3-3.5 GeV, ~0.68 at 3.5-4, ~0.84 at 4-4.5, >0.92 above 5 GeV.
    # A slope of 0.03 (ptMax4Slope03, v21) gave 12-18% more fake jets in QCD at
    # equal real-jet yield, growing with pileup.
    "ptMax4": {
        "improvedVertexAssociation": True, "trackMatchedVertexAssociation": True,
        "central_eta_edges": [0.0, 0.5, 1.0, 1.5, 2.0, 2.5],
        "central_MedEtaSF": [0.60, 0.56, 0.36, 0.35, 0.35],
        "central_MinNeutralPtSlope": 0.015,
        "ptMaxCharged": 4.,
        "usePUTierRescue": True,
        "puTierRescueMarginCap": 5.0,
    },
}

# Signal-vertex re-ranking prototype (2026-10-28), NOT in DEFAULT_VARIANTS:
# "ptMax4" with the scouting vertices re-sorted by ScoutingPrimaryVertexSorter
# (PhysicsTools/PatFromScouting) before the candidate association, so vertex
# 0 -- the vertex CHS and PUPPI treat as the signal vertex -- is chosen by the
# offline physics-object score ("trackJets": anti-kT 0.4 track-jet pT^2,
# lepton pT^2, track MET, pT-error-scaled tracks) instead of taking the online
# vertex 0. Motivation: low-pT PUPPI jet losses in v19 are strongly
# event-correlated (both of two 20-60 GeV QCD jets lost 10x more often than
# independent losses would give) and ~5% of DY events have both Z muons off
# vertex 0. Enable with the test config's prototypeSortedPV=True (these
# variants only) or addSortedPV=True (on top of DEFAULT_VARIANTS). Local
# 4000-event runs (2026-10-28): vertex 0 within 300 um of the generator vertex
# 77->88% (QCD HT-100to200), 92->98% (DY with a Z); sumPt2 was worse than
# trackJets in every sample and is dropped. A score-ratio or score-difference
# guard on the switch did not help: on full v21 statistics (2026-11-02,
# analysis/results/sortedpv_guard_scan.py, _subsets.py, _mva.py; logs in
# results/v21/) a ratio guard at R = 1.5 gains +0.01 to +0.17 points of right
# vertex 0 but costs 1.2 points in QCD HT-100to200; the best possible guard on
# everything the sorter knows (calibrated BDT) gains <= 0.4 points (HH, DY) at
# no QCD cost. The re-sorting is in production since 2026-10-30.
SORTED_PV_PROTOTYPE_VARIANTS = {
    "ptMax4SortedPV": dict(DEFAULT_VARIANTS["ptMax4"], sortedPrimaryVertex="trackJets"),
}
