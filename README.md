# ScoutingPuppiCalibration

Calibration and validation of PUPPI (and CHS/plain) jets built from Run-3 HLT scouting candidates, used for
the scouting VVV analysis. Builds on the CMSSW branch `scoutingPuppi` (scouting PUPPI: the PUPPI changes,
PhysicsTools/PatFromScouting/python/scoutingPuppi_cff.py), which is stacked on `derivedScoutingv3` (the scouting
MiniAOD-like collections and NanoAOD).

## Installation

The package lives in the CMSSW `src` area as the `ScoutingPuppiCalibration` subsystem:

```
cmsrel CMSSW_17_1_0_pre1
cd CMSSW_17_1_0_pre1/src
cmsenv
git cms-init
git cms-merge-topic JanFSchulte:scoutingPuppi
git clone <this repository> ScoutingPuppiCalibration
scram b -j 8
```

## Contents

- `Calibration/plugins`: `PuppiRawAlphaToValueMapProducer` (per-candidate PUPPI alpha diagnostics).
- `Calibration/python`: `scoutingPuppiCalibration_cff.py` (PUPPI variants, jet/candidate tables, offline
  comparison), `variants.py` (the PUPPI parameter variants).
- `Calibration/test`: `cmsRun` configurations, e.g. `scoutingPuppiCalib_mc_cfg.py`.
- `Calibration/crab`, `Calibration/slurm`: job submission for the calibration productions.
- `Calibration/analysis`: standalone Python analysis (uproot/awkward/correctionlib, available after `cmsenv`):
  data/MC matching, response curves, the correctionlib export, offline PUPPI re-tuning.
- `Calibration/data/jec`: AK4PFHLT JEC text files.
