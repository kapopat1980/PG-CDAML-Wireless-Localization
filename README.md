# PG-CDAML Reproducibility Package

Companion materials for **Physics-Guided Cross-Domain Learning for Robust Wireless Localization** by Kalpesh Popat and Divyakant Meva, Faculty of Computer Applications, Marwadi University, Rajkot, Gujarat, India.

## Scope and evidence boundary
This repository supports the executed modality-specific experiments reported in the manuscript. HALOC Wi-Fi CSI and DeepUWB CIR are independent public datasets and MUST NOT be paired sample-by-sample. End-to-end synchronized CSI+CIR fusion is a proposed extension and is not represented as an executed experiment here.

## Public datasets
- HALOC: obtain from the dataset source cited in the manuscript. Preserve the official sequence split (0-3 training, 4 validation, 5 test) and temporal-window protocol.
- DeepUWB: obtain from the dataset source cited in the manuscript. The reported CIR correction uses leave-one-room-out evaluation.

Dataset files are not redistributed in this package. Follow the original dataset licenses and citation requirements.

## Repository structure
- `src/` experiment/preprocessing scripts retained from the executed study.
- `results/` machine-readable CSV outputs used in the manuscript revision.
- `figures/` manuscript figures generated from executed results plus the conceptual PG-CDAML architecture figure.
- `docs/` repository and release notes.

## Reproducibility principles
1. Never mix HALOC and DeepUWB into artificial multimodal pairs.
2. Fit preprocessing/model parameters on training data only.
3. Keep held-out sequences/rooms isolated from model selection.
4. Distinguish coordinate localization (HALOC) from ranging-error correction (DeepUWB).
5. Label literature-reported numbers separately from reproduced measurements.
6. Report negative results and failed regularizers rather than selectively omitting them.

## Environment
Python 3.10+ is recommended. Typical dependencies are NumPy, pandas, scikit-learn, matplotlib, and joblib. Exact package versions should be frozen from the machine used for the final archival rerun before the Zenodo release.

## Archival release checklist
Before creating the GitHub/Zenodo release:
- rerun all public scripts from a clean environment;
- freeze exact dependencies into `requirements.txt` or `environment.yml`;
- add the final Git commit hash and Zenodo DOI;
- verify all CSVs and figures regenerate from documented commands;
- add the final journal citation/DOI after publication.

## Citation
A `CITATION.cff` template is included. Replace repository URL, Zenodo DOI, and publication DOI when available.

## Contact
Corresponding author: Dr. Kalpesh Popat, kapopat@gmail.com
