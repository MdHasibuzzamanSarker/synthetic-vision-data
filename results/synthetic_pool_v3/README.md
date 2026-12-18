# Larger synthetic pool review — in progress

Responsible project reviewer: Hasib. Visual inspection and recorded decisions: Codex. This is not an independent human inspection. Visual judgments can be wrong and do not guarantee training usefulness.

## Verified review progress — December 9

Nine classes have been downloaded, verified and visually reviewed. There are 900 reviewed attempt rows: 898 generated images and two safety-filtered attempts. Of these, 688 candidates pass quality review before final selection. Cross-class RGB pixel checks found no exact duplicates among the 898 saved training images. Near-duplicate similarity was not measured. The full pool is not frozen or used for training.

| Class | Quality pass | Review |
| --- | ---: | --- |
| airplane | 70 | complete |
| automobile | 86 | complete |
| bird | 81 | complete |
| cat | 87 | complete |
| deer | 63 | complete |
| dog | 82 | complete |
| frog | 73 | complete |
| horse | 74 | complete |
| ship | 72 | complete |
| truck | pending | recovery required |

Individual class CSVs preserve all decisions and failure reasons. `quality_review_partial.csv` combines only completed classes and must not be used to freeze the full pool. The ship review inspected all five paired contact sheets and one full-resolution borderline original; 72 ship images passed and 28 failed. Source images and historical manifests remain unchanged.

## Review rule and selection boundary

Require correct class identity in the original and useful class identity in the actual 32-pixel copy without severe identity-obscuring artifacts. The paired training copies are enlarged with nearest-neighbor interpolation. Reject tiny or low-contrast subjects, severe identity-obscuring crops, competing objects and ambiguous labels before sampling, without using classifier scores to choose images. Apply the same rule across classes. Do not relax it to reach 50 candidates; generate more if a class falls short.

Two deer candidates (`v3_04_deer_028`, `v3_04_deer_063`) had antelope-like features and uncertain deer identity on original inspection; conservatively excluded rather than asserting a definitive species identification. The two safety-filtered attempts have no image to review and cannot enter training.

## Recovery and next steps

The saved Colab output confirms the original run completed all 1,000 attempts, including 100 truck candidates, but the original runtime has expired (no active sessions). The truck ZIP and master audit were not saved locally. Nine class ZIPs are preserved.

Ignored `data/generate_truck_recovery_READY.ipynb` regenerates only the 100 original truck task records, with the same planned IDs/prompts/seeds and pinned generator recipe. Exact task equality against the saved original configuration was verified locally. This is a new recovery execution: runtime/package differences can change pixels. It uses a separate output directory and audit filename. It is uploaded at https://colab.research.google.com/drive/1aZLP6XZTGObxJak7WZWrvW2jMs0HEiJC and the pinned-library setup cell started on T4 on December 9. Download both its truck ZIP and recovery audit before the session expires.

Review all recovered trucks, verify their source files, then reconstruct a clearly labeled combined audit from the nine preserved class manifests plus the recovery manifest/configuration. Do not claim the lost original master audit was recovered. Record configurations per execution rather than hiding any package/device differences. Package nested balanced 100/250/500 selections only after all classes pass review and duplicate checks. Train all four fixed-total conditions together on that single frozen pool. Full ratio training remains unrun.

## Completed pool, December 9

Truck recovery is downloaded, verified and reviewed: 54/100 quality passes. The full reconstructed pool has 1,000 attempts, 998 generated images, two filtered attempts and 742 quality passes. `quality_review.csv` contains all 1,000 review records; `full_integrity_summary.json` records every source ZIP/config/manifest hash and the distinct truck recovery provenance. Earlier partial summaries remain historical snapshots. All five truck contact sheets were inspected; per-image rejection reasons are in `truck_quality_review.csv`.

All ten class archives and generated images pass CRC/hash/RGB/dimension checks; no exact duplicate training RGB arrays were found. Near duplicates were not assessed. Truck recovery used Pillow 13.0.0 versus 11.3.0 for the original nine classes, with matching recorded model/settings and other package versions. The original master audit was lost; the combined audit is explicitly reconstructed.

Balanced nested quality selections of 100/250/500 are frozen under `results/amount_selection_v3/`. The main training notebook runs four fixed-total conditions with three seeds each. Dataset images and the self-contained READY notebook are ignored under `data/`; full-pool training remains pending. Responsible reviewer: Hasib. Visual inspection and recording: Codex.

Training update, December 10: the full 12-run fixed-total sweep is complete and independently verified. See `../replacement_pool_v3/README.md`. Earlier pending statements above describe preparation status at the time.
