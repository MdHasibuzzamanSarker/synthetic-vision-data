# Can Fake Images Improve Real Models?

## Active repository

This GitHub repository contains the split script, [README](README.md), and project plan. The presentation PDF is kept locally.

## Current experiment direction after Presentation 2 feedback

**The next study uses replacement, with exactly 5,000 training images per condition.** Increase synthetic images by removing the same number of real images. Hold the model, training duration, batch size, validation set and paired training seeds fixed. The previously completed additive pilots remain historical results, not results for this replacement study. D33 and `results/FIXED_TOTAL_PROTOCOL.md` define the revised design. Existing amount/selection training code still implements the old additive design and must be revised before use.

## Current review status

**Image review: complete. Responsible project reviewer: Hasib (Md. Hasibuzzaman Sarker).** See `results/REVIEW_STATUS.md`. Codex provided review support; frozen experiment exports retain their original metadata. Historical review-status wording in those exports is not an outstanding task.

## What this project is about

We will generate synthetic training images and test **when they improve computer vision models on real images**. The central comparison is a model trained with real data only versus the same model trained with different amounts and selections of synthetic images. We will start with image classification, then consider object detection if time and resources allow.

Our questions are:

1. Does adding synthetic training data improve performance on real images?
2. How does performance change as the synthetic amount grows?
3. Does selecting images for quality and diversity work better than random selection?
4. Can synthetic images replace some real images when the total training set size stays constant?
5. Are any gains consistent across classes and repeat runs?

This plan develops the proposal in our presentation, `Can_Fake_Images_Improve_Real_Models.pdf`, prepared by both teammates. The PDF is kept locally and is not included in the repository. The presentation calls for a real-only baseline, generated images for the same classes, quality checks, increasing synthetic ratios, the same model architecture, and evaluation on the same real test set. It identifies CIFAR-10 as the starting dataset.

## Dataset scope

| Dataset | Planned role | Status |
| --- | --- | --- |
| CIFAR-10 | First classification experiment: ten classes and a standard real test set. | Starting point from presentation |
| Pascal VOC | First possible object detection extension; generated images will also need checked bounding boxes. | Proposed |
| COCO subset | Possible second detection test using a small, chosen class set. | Optional |
| Custom domain-specific dataset | Application study if a suitable labeled dataset and permission to use it are available. | Optional |

Completing the CIFAR-10 study is the first deliverable. The detection and custom-dataset work depends on pilot results, compute, and available labels.

## Purpose of the first code file

`scripts/make_cifar10_split.py` prepares the real-data split needed **before** training any model. If each experiment picks different real images, a score difference could come from an easier or harder split rather than from synthetic data. The script makes that choice once in a repeatable way.

- **Input:** the five `data_batch_1` through `data_batch_5` files from the trusted, official CIFAR-10 Python download. It reads their class labels in standard batch order; it does not download or copy image data.
- **Action:** with a recorded random seed, it selects the same number of training and validation examples from each of CIFAR-10's ten classes. It checks that every class has enough examples and that requested counts are positive. Training and validation indices cannot overlap.
- **Output:** a JSON manifest containing the seed, per-class requested counts, and sorted image indices for the two subsets. Later training code should use these indices so every condition sees the same real images.
- **Test-set boundary:** the script never opens CIFAR-10's official test batch. That set must remain untouched until final evaluation.
- **Current state:** an end-to-end smoke test on temporary example labels checked determinism, class balance, and non-overlap. The script has not yet been run on the real CIFAR-10 files.

The script does **not** train a model, generate synthetic images, or show whether synthetic data helps. It establishes the controlled real-data starting point for those later experiments. The proposed defaults of 500 training and 100 validation images per class are recorded as decision D3 and can be revised after a pilot.

## Hypotheses

- A useful amount of synthetic data may improve real-test performance over real-only training.
- Gains may level off or reverse when synthetic images become too numerous, repetitive, or unrealistic.
- At equal synthetic counts, selecting quality and diversity may outperform random selection.

These are hypotheses, not promised results. Negative and mixed findings belong in the final report.

## Experimental protocol

### Phase 1: Real-data baseline

1. Use the official CIFAR-10 test set only for final evaluation. Do not use it to write prompts, filter synthetic images, tune the model, or choose a strategy.
2. Make one fixed, class-balanced training subset and a separate real validation subset from CIFAR-10's training split. Save image IDs and the split seed.
3. **Proposed main scale:** 500 real training images per class (5,000 total) and 100 real validation images per class (1,000 total). Start with a smaller pilot if generation or training costs demand it.
4. Train a real-only baseline. Keep its architecture, initialization policy, preprocessing, training schedule, and checkpoint rule the same in subsequent conditions.

### Phase 2: Synthetic candidate pool

1. Choose one generator for the first controlled study. Log its model/version, prompts, settings, seeds where available, class labels, image IDs, and generation date.
2. Generate class-balanced candidates with varied backgrounds, viewpoints, lighting, colors, and object appearances.
3. Write minimum rejection criteria before reviewing the final pool: wrong class, severe distortion, unreadable content, and near duplicates. Review a class-balanced sample manually; log generated and rejected counts.
4. Keep validation and test images entirely real. If reference images are used during generation, take them only from the allowed real training split and record that use.

### Phase 3: Amount of synthetic data

**Historical proposal, superseded for the next study by D33:** the augmentation sweep kept all 5,000 real training images and added synthetic images. The percentage names below mean synthetic count **relative to the real training count**:

| Condition | Real | Synthetic | Total | Synthetic share of total |
| --- | ---: | ---: | ---: | ---: |
| Real only | 5,000 | 0 | 5,000 | 0% |
| Add 25% | 5,000 | 1,250 | 6,250 | 20% |
| Add 50% | 5,000 | 2,500 | 7,500 | 33.3% |
| Add 100% | 5,000 | 5,000 | 10,000 | 50% |

Keep class counts balanced. This sweep tests whether *adding* synthetic images helps, but a gain might partly come from having more total images. Run a second, **fixed-size replacement** comparison with 5,000 total training images at 0%, 25%, 50%, 75%, and 100% synthetic. The 100% condition is synthetic-only training. Keep equal per-class counts in every mixture.

### Phase 4: Selection strategy

From the **same candidate pool**, compare these choices at the **same synthetic count** and with the same real images:

1. **Random:** random, class-balanced choice after minimum validity checks.
2. **Quality:** class-balanced choice using a written class-correctness and visual-quality rubric.
3. **Quality + diversity:** choose valid, high-quality images while reducing near duplicates and covering varied visual appearances.

If automated quality/diversity scores are used, verify them against a small manually reviewed sample. Freeze the rubric and candidate pool before the final comparison. Log selected image IDs. Choose the count for this comparison using real **validation** performance from the augmentation sweep, never test performance.

### Phase 5: Training and evaluation

- Use the same model architecture, initialization policy, preprocessing, optimizer, training budget, and real-validation checkpoint rule for all matched conditions. The exact model is an open decision; a pretrained model is allowed if compute is limited.
- Use at least three training seeds for the main comparisons if feasible. Keep the data split fixed. If only one seed is possible, label conclusions preliminary.
- Evaluate final checkpoints on the untouched real test set. Report classification accuracy, macro F1, per-class accuracy, confusion matrix, differences from the real-only baseline, and variation across seeds.
- Record training time and how many synthetic images were generated, rejected, and used. Inspect classes and examples where synthetic data hurts.
- For a detection extension, use real held-out test images and report mAP at IoU 0.5 and mAP averaged from 0.5 to 0.95. Generated detection images need checked bounding-box labels; class labels alone are insufficient.

## Two-person work plan

These assignments are **proposed** from the names in the presentation and can be changed after both partners review them.

| Teammate | Primary ownership | Cross-review |
| --- | --- | --- |
| Data preparation lead | Dataset split, generation prompts, candidate images, quality review, and selection manifests. | Check training settings and confirm test data never enters training or selection. |
| Md. Hasibuzzaman Sarker | Real-only baseline, training/evaluation pipeline, repeat runs, plots, and result tables. | Check synthetic labels, filtering rules, and fairness of strategy comparisons. |
| Both | Approve the frozen protocol, inspect a shared image sample, interpret results, and write the report and presentation. | Review each other's results before publication. |

Keep a shared experiment log with run ID, code commit, data/synthetic manifest IDs, model settings, seed, validation score, test score, runtime, and notes. Store code, configurations, prompt templates, split/selection manifests, filtering rules, result tables, and analysis scripts in Git when practical. Keep large datasets, generated images, and model weights outside Git, with their storage locations and retrieval steps documented.

## Milestones and deliverables

| Milestone | Work | Evidence of completion |
| --- | --- | --- |
| 1. Setup and pilot | Confirm generator and compute access; create a small split; train a baseline pilot; generate and inspect a small batch from all ten classes. | Split manifest, pilot metrics, quality notes, time/cost estimate. |
| 2. Freeze baseline and pool | Fix the main split and training recipe; train the real-only baseline; generate and check the candidate pool. | Baseline results, prompt/settings log, candidate manifest, rejection counts. |
| 3. Test amounts | Run the augmentation sweep and repeat seeds where feasible. | Real-test accuracy/F1 table and performance-versus-amount plot. |
| 4. Test selection and replacement | Compare the three selection strategies at equal count and run fixed-size replacement conditions. | Strategy table, replacement plot, class-level failure analysis. |
| 5. Extend and report | Decide whether to add VOC, COCO subset, or a custom dataset; write methods, results, and limitations. | Reproducible configs/code, final figures, report, presentation. |

## Weekly push cadence

Push at least one small, reviewed **code** improvement to the project repository each week **before Friday**. Aim for Thursday so there is time to fix a failed push. An increment can be a dataset split script, a training command, an experiment log tool, or one result plot; it does not need to be a whole milestone. This plan is also published for the team to review; its publication does not replace the ongoing code cadence.

| Increment | Small deliverable |
| --- | --- |
| First corrected push | Deterministic CIFAR-10 split script. |
| Second code push | Run the split script on the official CIFAR-10 training batches and add a reproducible split manifest. |
| Next push | Google Colab baseline notebook (`notebooks/cifar10_baseline.ipynb`), followed by a pilot run log after execution. |
| Later pushes | Synthetic generation manifest, quality rubric, one comparison, or one result figure at a time. |

Each push should have a clear commit message and only the files needed for that increment. Record in the experiment log what was completed and what remains.

## Decision log

**Confirmed from the presentation** means the presentation already proposes it. **Proposed** means this document makes a concrete choice for both partners to review. **Open** means the choice requires information we do not yet have.

| ID | Decision and status | Why / consequence |
| --- | --- | --- |
| D1 | **Confirmed from presentation:** Start with CIFAR-10. | Provides a manageable first classification experiment. |
| D2 | **Confirmed from presentation:** Compare increasing synthetic amounts using the same architecture and a real-only baseline, then evaluate on the same real test set. | These controls directly address the research question. |
| D3 | **Proposed:** Use 500 real training and 100 validation images per class for the main study. | Limits generation/training cost while keeping a separate real validation set. Revisit after the pilot. |
| D4 | **Proposed:** Define 25%, 50%, and 100% as added synthetic counts relative to the fixed real count. | Removes ambiguity in the presentation's ratio wording; the table shows actual mixture shares. |
| D5 | **Proposed:** Add a fixed-size replacement study, including synthetic-only training. | Separates data-source effects from the effect of having more images. |
| D6 | **Proposed:** Compare random, quality, and quality-plus-diversity selection from one pool at equal count. | Makes the strategy comparison interpretable. |
| D7 | **Proposed:** Use at least three model training seeds for main comparisons if feasible. | Estimates variation from training randomness. |
| D8 | **Proposed:** Try Pascal VOC before a COCO subset for detection. | Keeps the first detection extension smaller; both remain optional. |
| D9 | **Proposed:** Split primary ownership between data/generation and modeling/evaluation, with cross-review. | Gives both teammates clear roles and shared checks. |
| D10 | **Open:** Choose generator, model architecture, compute budget, and quality/diversity scoring after the pilot. A virtual machine is available for training and tests, but its specifications and access method are not yet recorded. | Their practicality depends on available tools, cost, and image quality. Log versions and settings once chosen. |
| D11 | **Open:** Choose an extension dataset and classes. | Detection needs bounding-box labels, and no custom dataset is identified yet. |
| D12 | **Confirmed from team workflow, corrected:** Push at least one small code improvement every week before Friday; target Thursday for a buffer. | Keeps progress visible while each pushed change is small and reviewable. |
| D13 | **Confirmed by correction:** The first code increment is `scripts/make_cifar10_split.py`. | A fixed, class-balanced split is needed before fair baseline and synthetic-data comparisons. It is small, uses only Python's standard library, records the seed and chosen indices, and leaves the official test set untouched. |
| D14 | **Confirmed by later team request:** Publish `PROJECT_PLAN.md` so both teammates can review it in Git. Keep the local README and source presentation PDF ignored. | The plan is now a shared working document; the earlier local-only choice is superseded. |
| D15 | **Confirmed by team correction:** Move the tracked project files to `fall26/sythetic_data_for_vision` and use the team repository for subsequent pushes. Remove the old fork from this checkout's active remotes. | This decision identified the team’s GitLab repository at the time. The earlier fork remains in GitLab as a historical project, but is no longer the working destination. |
| D16 | **Completed:** Use the official CIFAR-10 Python archive, seed 42, 500 training and 100 validation images per class for the first manifest. Keep the archive and images outside Git; commit only the split indices. | The archive supplied in Downloads matched MD5 `c58f30108f718f92721af3b95e74349a`. The manifest fixes the real-data split for later comparisons. |
| D17 | **Confirmed by user request:** Use a `.ipynb` notebook for baseline training in Google Colab. | Allows both partners to run the experiment in a browser with available Colab compute. |
| D18 | **Proposed pilot defaults:** Two-convolution CNN, Adam (0.001), batch size 64, three epochs, training seed 42; recreate the canonical split and verify its checksum. | Keeps the first notebook small and self-contained. Review the recipe before the main study; record actual results only after execution. |
| D19 | **Initial generation choice:** Stable Diffusion 1.5, ten attempts per class, 512 x 512 originals and 32 x 32 training copies; log prompts/settings/seeds and require manual label review. | A small reproducible quality pilot before generating the larger training pool. The notebook preserves the default safety checker and records filtered attempts. |
| D20 | **Completed at user request:** Record an AI visual accept/reject review of all 100 pilot candidates; keep the original images and generation manifest unchanged. | 68 accepted and 32 rejected, with per-image reasons and reviewer identity. Initial review stage is preserved in the audit export; current project review is complete under Hasib’s responsibility. Class imbalance and the small pool size must be addressed before the main experiment. |
| D21 | **Second pilot completed November 29, 2026, with user approval:** Generate another ten candidates per class using `notebooks/generate_synthetic_samples_v2.ipynb`, seeds 3026–3125, and prompts requesting a large centered subject. Keep the same pinned model revision, resolution, inference steps, guidance, and safety checker. | The first review rejected many tiny or unclear objects. Separate image IDs and output directory preserve batch one. Prompts and seeds both change, so acceptance differences are descriptive and cannot isolate a prompt effect. Initial AI review: 95 accepted, 3 rejected, 2 generator-filtered attempts. Initial review-stage metadata is preserved; the subsequent review and synthetic training pilots are completed below. |
| D22 | **Exploratory smoke test authorized November 29, 2026:** Select ten AI-accepted images per class from both batches by a seeded random sample (seed 42, sorted image IDs first). Rerun real-only and real-plus-100-synthetic training in the same Colab session, with identical initial weights, split, three epochs, CNN, optimizer, batch size and normalization. | Makes a small balanced pipeline check possible now. Current project review is complete under Hasib’s responsibility; the original authorization and metadata remain recorded. The extra 100 images are 2% of the real count (1.96% of the mixed set); this is below the main study's proposed ratios. Equal epochs give the mixed arm slightly more optimizer updates. A single small pilot cannot establish a reliable synthetic-data benefit. |
| D23 | **Second visual pass completed November 29, 2026 at user request:** Record the selected 100-image review under the requested title “Hasib’s review pass,” prepared with Codex support; current project review is complete under Hasib’s responsibility. Retain 99 candidates and flag `09_truck_009` for exclusion from future use. | The truck becomes class-ambiguous at 32 x 32. Review occurred after aggregate training results were known and is not independent or blinded. Preserve the frozen 100-image run and its scores; future cleaned/balanced selections require new manifests. The title does not imply Hasib personally performed or approved this review. |
| D24 | **Completed November 29, 2026; repeated pilot:** Preserve the original 100-image smoke test. Replace `09_truck_009` with previously unused accepted `v2_09_truck_001`, inspected in the original and enlarged 32-pixel contact sheet. Freeze selection SHA-256 `12d2aaf7fc64434a4199c4d9b8a482bb0f509260c485695a1b10985a687b8ba7`, then run paired real-only/mixed seeds 42, 43, 44 with the same three-epoch recipe. | The replacement is a clearly recognizable pickup at training resolution. Rerunning seed 42 prevents mixing scores from different selections. Summarize each seed plus mean/sample SD; three seeds do not cover variability across generated pools. Export presentation charts from actual logs and publish code/small audit artifacts to the project repository. Larger count/selection-strategy experiments remain outside this repeated pilot. |
| D25 | **Larger-pool experiment authorized; implementation in progress:** Target 500 quality-accepted images, 50 per class. Begin with up to 100 generation attempts per class (1,000 candidates), using separate v3 IDs/seeds, compact prompts, batched inference and the pinned Stable Diffusion 1.5 revision/settings. | Oversampling allows for safety filtering, wrong labels and poor quality. Preserve all attempts and separate original-class validity from quality at 32 x 32. No new outcome is claimed until generation, review and training complete. |
| D26 | **Comparison design fixed before execution:** Keep 5,000 real training/1,000 real validation images; quality-selected nested additions of 100, 250 and 500; compare random versus quality selection at 500 from a common correctly labelled candidate pool. Use the same CNN, normalization, Adam 0.001, batch size 64, three epochs and seeds 42/43/44 (15 runs including real-only). | Random selection passes class-validity and exact-duplicate checks but does not require the 32-pixel quality pass; quality selection does. Freeze IDs before training; never select by validation performance. Equal epochs increase optimizer updates with synthetic amount, so a content-only causal claim is not justified. |
| D27 | **15-epoch comparison authorized November 30, 2026; execution prepared:** Rerun real-only and real-plus-100-synthetic from scratch with seeds 42/43/44 and the same revised manifest, real split, model and optimizer settings, extending the schedule from 3 to 15 epochs. Keep a separate experiment/output directory and retain all six runs. | Presentation preparation takes priority over new image generation. Equal epochs produce 1,185 versus 1,200 updates. Save best and final-epoch validation scores, reload selected checkpoints, and export per-class/confusion diagnostics. Actual backend/software differences must be recorded; no new score is claimed before a verified completed run. |

### Implementation plan for the balanced smoke test

Use `results/synthetic_smoke_seed42/selection_manifest.json` to freeze the 100 selected IDs, their source batch, labels, image hashes, review provenance, and the selection seed before training. Package only their 32 x 32 images with this manifest in ignored `data/synthetic_smoke_seed42.zip`; verify every selected record is accepted, with ten distinct images per class and no rejected/filtered candidates. The small manifest is shared in Git; images remain outside Git.

Create `notebooks/cifar10_synthetic_smoke.ipynb` using the existing baseline's split, preprocessing, model and training loop. Verify the uploaded synthetic ZIP against a fixed manifest checksum and all image checksums before constructing the dataset. Train fresh real-only and mixed models, resetting seeds and recording equal initial-weight hashes, independent optimizer state, actual image counts, optimizer updates, package versions, validation history and checkpoints. Validation always uses the same 1,000 real images; the official test set stays untouched. Download the result ZIP, verify its contents and counts, and record the observed results here without claiming a final accuracy improvement. Keep the earlier notebooks and result logs intact.


### Balanced synthetic smoke test completed (November 29, 2026)

`notebooks/cifar10_synthetic_smoke.ipynb` ran on the same Colab T4 used for batch two. A temporary runner supplied the prepared ZIP and executed the notebook code; no generated pixels are embedded in the tracked notebook. The CIFAR-10 download and split checksum passed, as did the fixed synthetic selection manifest, all selected image checksums, RGB dimensions and ten-per-class counts. Seeds were reset before each arm, and both recorded initial-weight SHA-256 `b07711e93ab284ab9874465d65f3594037c74487f478afe5418a8d5746d971eb`.

| Epoch | Real-only validation accuracy | Real + 100 synthetic validation accuracy |
| --- | ---: | ---: |
| 1 | 38.7% | 38.1% |
| 2 | 44.4% | 48.1% |
| 3 | 48.7% | 49.3% |

Both best checkpoints occurred at epoch 3. The observed difference is **+0.6 percentage points**, or six more correct predictions out of 1,000 real validation images. The real-only history reproduced the earlier baseline's accuracies. This is one exploratory training seed with a small synthetic addition ; it does not establish a reliable synthetic-data benefit. Equal epochs also produced 237 versus 240 optimizer updates, so data source is not the only changed factor.

The downloaded `cifar10_synthetic_smoke_seed42.zip` passed ZIP integrity checks. Its split and selection manifests exactly match the repository, both checkpoints are present, and per-arm settings/initial weights match. Checkpoints have not been independently loaded or evaluated here. Audit logs, metrics and the comparison are in `results/synthetic_smoke_seed42/`; weights remain in Downloads outside Git. The run used PyTorch 2.14.1+cu130 and Torchvision 0.29.1+cu130. Neither arm loaded the official test set.

Next, both partners should confirm the image reviews and agree on the main training recipe. Then test larger balanced synthetic counts and repeated training seeds, with count-matched selection-strategy comparisons. Do not change which images belong to this completed pilot after seeing its scores.


### Revised balanced pilot repeated across three seeds (November 29, 2026)

The 100-image selection was revised before training by replacing `09_truck_009` with unused accepted `v2_09_truck_001`, visually inspected in the original and at 32 x 32. All other 99 selected records are preserved. The new manifest hash is `12d2aaf7fc64434a4199c4d9b8a482bb0f509260c485695a1b10985a687b8ba7`. `notebooks/cifar10_synthetic_repeat.ipynb` ran paired real-only/mixed conditions for seeds 42, 43, 44 in a fresh T4 runtime, with identical initial weights within each pair and independent optimizers. Canonical real-data split, CNN, normalization, Adam 0.001, batch size 64 and three epochs remain unchanged.

| Seed | Real-only validation accuracy | Real + 100 synthetic | Difference (points) |
| --- | ---: | ---: | ---: |
| 42 | 48.7% | 49.1% | +0.4 |
| 43 | 49.9% | 47.1% | -2.8 |
| 44 | 48.8% | 47.2% | -1.6 |
| Mean | 49.13% | 47.80% | -1.33 |

Across seeds, sample SD is 0.67 points for real-only, 1.13 for mixed and 1.62 for paired differences. The first run's small gain did not hold consistently: revised seed 42 improved 0.4 points, seeds 43/44 declined. Do not pool the earlier different-selection 49.3% result with these runs or claim a general synthetic-data benefit/harm. Main amount/selection-strategy experiments remain future work.

The downloaded repeated-pilot ZIP, manifests, all six logs/checkpoint presence and recomputed statistics passed verification. Weights remain outside Git. Detailed results and limits: `results/synthetic_repeat_v2/RESULTS.md`. PNG/SVG charts and a regeneration script are under its `figures/` directory. Review-example pixels remain in ignored `data/presentation_figures/`. A slow dataset transfer was interrupted before training and retried with eight validated byte ranges from the canonical source; full MD5 and Torchvision checks passed (`download_audit.json`).

### First completed real-only pilot

Reviewed the user-provided Colab export, `real_only_baseline_pilot.zip`. The archive contains `metrics.json`, `best_model.pt`, and the split manifest. Archive integrity passed and the exported split exactly matches the repository manifest. The saved weights are present; they have not been independently loaded or evaluated here.

| Epoch | Training accuracy | Validation accuracy | Validation loss |
| --- | ---: | ---: | ---: |
| 1 | 30.64% | 38.7% | 1.7289 |
| 2 | 43.44% | 44.4% | 1.5294 |
| 3 | 50.82% | 48.7% | 1.4547 |

Best checkpoint: epoch 3, validation accuracy 48.7% (487 of 1,000 images). The run used the D18 pilot settings, 5,000 real training images, 1,000 real validation images, and a Tesla T4. The original run log is saved at `results/real_only_pilot_seed42/metrics.json`. The model weights remain in the downloaded ZIP outside Git. This is a single three-epoch pilot, not a final test score or evidence that synthetic data helps. Validation accuracy improved and validation loss decreased throughout this run.

### Synthetic quality pilot completed (November 28, 2026)

The generation notebook ran in Colab on a Tesla T4 and downloaded `synthetic_pilot_seed2026.zip` (44,549,507 bytes). All 100 attempts produced saved candidates: ten per class, zero generator-filtered outputs. Verification passed for ZIP integrity, all 200 image checksums, 512 x 512 originals, 32 x 32 training copies, and the 100-row review CSV. Ten paired contact sheets are included. The exact model revision was `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`.

Images and contact sheets are extracted under ignored `data/synthetic_pilot_seed2026/`. Small audit files are copied to `results/synthetic_pilot_seed2026/`: `run_config.json`, `manifest.json`, and `quality_review.csv`. The first AI visual review is complete: **68 accepted and 32 rejected**. Decisions and reasons are in `results/synthetic_pilot_seed2026/quality_review.csv`; the method and per-class counts are in `results/synthetic_pilot_seed2026/REVIEW_SUMMARY.md`. The accepted pool was not class balanced; current review status is recorded in `results/REVIEW_STATUS.md`. An initial look at the airplane and frog contact sheets showed why review matters: some airplanes are too small to distinguish after resizing, and `00_airplane_009` appears to show a boat/coastal scene rather than a clear airplane. These initial flags were considered in the recorded AI review. The review is not evidence of model improvement; both teammates should check it before selecting the main training pool.


### Second synthetic quality pilot completed (November 29, 2026)

The v2 notebook ran in a fresh Colab T4 runtime after the user authorized reinstalling the generation libraries. It used seeds 3026–3125 and prompts requesting prominent centered subjects, preserving the model revision and generation settings from batch one. The downloaded `synthetic_pilot_v2_seed3026.zip` is 44,376,793 bytes: 100 attempts, 98 saved candidates, two safety-filtered deer attempts. ZIP integrity, all 196 image hashes, RGB PNG dimensions, and class attempt counts passed.

The initial AI visual review recorded **95 accepts, three rejects, and two generator-filtered attempts**. Per-class accepted counts are 10 for every class except bird (9) and deer (6). See `results/synthetic_pilot_v2_seed3026/REVIEW_SUMMARY.md`, review CSV, and accepted manifest for rationale, borderline cases, provenance, and limitations. Images are under ignored `data/synthetic_pilot_v2_seed3026/`. Current project review is complete; see `results/REVIEW_STATUS.md`. Different prompts and seeds mean the 68-to-95 acceptance difference cannot isolate a prompt effect or demonstrate a training benefit.

The first-pass reviews produced 163 provisional accepted images, with deer limiting a balanced pool to ten per class. A 100-image balanced subset was subsequently selected and used in the completed smoke test documented above. The later second pass flagged one selected truck for future exclusion; the completed run remains frozen. Larger generation runs and the main comparisons remain future work.

### Synthetic quality pilot

Use `notebooks/generate_synthetic_samples.ipynb` in Colab with a GPU. The current uploaded notebook is [available in Colab](https://colab.research.google.com/drive/1SitmYZi5lxMYGr54LjGMRhcpQy1MeYkI). It attempts ten images per CIFAR-10 class (100 attempts), using Stable Diffusion 1.5 via Diffusers. The initial settings are 512 x 512 generation, 25 inference steps, guidance 7.5, and distinct seeds starting at 2026. The exact model revision, prompts, package versions, and output checksums are recorded. RGB training copies are resized to 32 x 32 with LANCZOS; originals are retained for review. Generated labels start unverified; the pilot reviews and current completed status are recorded in the review files.

The output ZIP includes originals, training copies, paired contact sheets, `run_config.json`, `manifest.json`, and `quality_review.csv`. Both partners should inspect class correctness, recognizability at 32 x 32, severe artifacts, and near duplicates, then record accept/reject decisions and reasons in the CSV. Safety-filtered attempts are logged without training images; accepted counts may therefore be below ten per class. This pilot is for generator quality, not the main synthetic-data comparison. The same-runtime generation cell can resume completed attempts with an unchanged configuration. Download the ZIP before the Colab runtime resets.

### Colab notebook workflow

Use `notebooks/cifar10_baseline.ipynb` in Google Colab: upload the notebook, select a GPU if available, and run its cells in order. It downloads CIFAR-10 and recreates the canonical split, checking the saved manifest's SHA-256. No GitLab credentials or separate manifest upload are needed. Download the result ZIP before the runtime disconnects.

The initial notebook uses a proposed small CNN with two convolution layers, random initialization, Adam at learning rate 0.001, batch size 64, and three pilot epochs. Both image sets use fixed channel normalization (mean/std 0.5); no augmentation is applied. These are pilot defaults, not a frozen main-study recipe. It records training/validation metrics and saves the checkpoint with the best validation accuracy. The synthetic-training smoke test is now completed and documented above; official test evaluation remains future work. A notebook that has not been executed in Colab must not be reported as a completed run.

### First CIFAR-10 split

The official Python archive is available from the [CIFAR-10 dataset page](https://www.cs.toronto.edu/~kriz/cifar.html). Its checked MD5 is `c58f30108f718f92721af3b95e74349a`. Run `scripts/make_cifar10_split.py` against its extracted `cifar-10-batches-py` directory to recreate `splits/cifar10_seed42.json`. The manifest contains indices into the five training batches in order; it does not contain images. The official test batch remains untouched.

The batch files store image data as NumPy arrays. The split script reads only the label portion of each pickle, so creating the manifest does not require NumPy or load the images. A test covers this case, and the generated manifest was checked for 500 training and 100 validation indices per class with no overlap.

### History on the previous fork (October 22, 2026, Eastern time)

The first push mistakenly published this plan and the presentation. The team then clarified that the weekly push should contain **small code**, not the plan. We restored the fork's original README, removed the plan and PDF from the branch's current files, and added the CIFAR-10 split script in commit `06bcd40e9afd5fac0432f783f1fd809b5fdb78a4`. Later, the team chose to publish this plan as a shared document. The presentation and local README remain on this computer and are listed in `.gitignore`; the README was also removed from Git's index while retaining the local file.

The split script was chosen because every later experiment needs a repeatable real training/validation split. A smoke test using temporary example labels verified that its output is deterministic, class balanced, and non-overlapping. At that point, the script had not yet been run on the official files. That step is now completed (D16).

GitLab rejected a rewrite of the earlier plan commit because the previous fork's `main` branch is protected. Consequently, the plan and PDF were removed from that branch's current files, but the earlier commit remains in the **previous fork's** Git history. This history is separate from the active `fall26` team branch.

For every change to a frozen decision, add a dated entry stating **what changed, why, who agreed, and which runs are affected**. Do not silently change the protocol after viewing test results.

## Next steps

1. Generate a larger reviewed balanced pool; decide the generation/compute budget and presentation deadline before scaling to the proposed 1,250 / 2,500 / 5,000 synthetic additions. The completed repeat used only 100 synthetic images.
2. Freeze the main training duration, then compare synthetic counts and equal-count selection strategies from a common candidate pool using matched training seeds. Consider a matched-update control to separate extra optimization from data-content effects.
3. Use `results/PRESENTATION_OUTLINE.md` and the numerical plots in `results/synthetic_repeat_v2/figures/` for the presentation. Include the original pilot and the inconsistent three-seed result, examples, limits and unfinished experiments. Keep validation distinct from final test accuracy.
4. Continue small weekly repository updates. Publish notebooks, small logs/manifests, plots and decision notes; retain generated images and weights outside Git.

### Second review of the completed smoke-test selection

See `results/synthetic_smoke_seed42/hasib_review_pass.md` and `hasib_review_pass.csv`. Hasib is the responsible project reviewer for the completed “Hasib's review pass,” with visual-review support recorded as Codex. All 100 selected images were rechecked: 99 retained (14 with cautions), one flagged for future exclusion (`09_truck_009`). No frozen selection, source review or completed training result was rewritten. The 49.3% mixed validation score still refers to the original 100 images. This is a post-training assistant review, not a blinded independent human review. Before another training run, make a new balanced manifest excluding the flagged candidate and document the new count/selection.

### Implementation plan: larger pool and amount/selection comparison

Extend the generation workflow in a new `notebooks/generate_synthetic_pool.ipynb`, keeping previous notebooks unchanged. Use manageable four-image batches and checkpoint logs/contact sheets/ZIPs after each class, so runtime loss does not erase the entire run. Save all seeds, prompts, batch sizes, model revision, safety flags and hashes; all new labels start unreviewed. Contact sheets show originals beside the actual training copies in pages of 20 candidates. Batched inference is a documented new-pool setting, not an exact reproduction of earlier single-image outputs.

Review all candidates into separate `class_valid` and `quality_pass` fields. Class-valid means the original visibly depicts the intended class; quality-pass additionally requires useful class identity at 32 x 32 without severe identity-obscuring artifacts. Keep rejections and reasons. The responsible project reviewer is Hasib; support/provenance follows `results/REVIEW_STATUS.md`. Do not start comparisons if fewer than 50 quality-passing distinct images exist in any class.

Use a standard-library `scripts/build_synthetic_experiment.py` to validate the review, exclude filtered/invalid/duplicate candidates, sample nested balanced quality sets, and freeze all IDs plus source hashes. Separate RNG streams define quality ordering (42) and random selection (43). Test balance, nesting, reproducibility under input reordering, incomplete review, insufficient quality counts, and filtered/duplicate exclusion before packaging.

Create `notebooks/cifar10_amount_selection.ipynb` from the repeated-training notebook. Verify the frozen dataset before training, reset seeds/optimizers for every condition, and save all 15 run logs/checkpoints plus amount/strategy tables and figures. Record actual optimizer updates and do not evaluate the official test set. Preserve all earlier results. Generation libraries may need installation in the temporary Colab runtime; request the action-time confirmation required by the computer-use skill only when ready to install.

### Fifteen-epoch presentation follow-up: preparation history (run now completed below)

`notebooks/cifar10_long_training.ipynb` extends the paired comparison to 15 epochs and preserves the original 3-epoch runs. The reviewed 100-image selection hash remains `12d2aaf7fc64434a4199c4d9b8a482bb0f509260c485695a1b10985a687b8ba7`. The notebook saves intermediate epoch histories, six checkpoints/metrics, paired statistics, full learning curves and best-checkpoint validation confusion matrices/per-class accuracy. The official test set remains untouched.

A self-contained copy at ignored `data/cifar10_long_training_READY.ipynb` embeds the exact reviewed 32-pixel dataset ZIP, so a user can upload one notebook to Colab and run all cells. The tracked notebook contains no embedded generated pixels. Both variants compile, the 15-point plot dimensions and update-count assertions were checked, and the embedded ZIP/manifest integrity passed. These preparation checks are not completed training.

At preparation time, browser control reported its host unavailable; native computer use could inspect some page state but had previously failed to accept input. A local fallback found an existing PyTorch environment, but importing it stalled; no local environment was modified or new model trained. A user-started Colab run or restored browser connection is needed to execute and obtain the new results. Once exported, verify all six logs and preserve negative/mixed outcomes before adding scores to the presentation.

### D28 — Fifteen-epoch follow-up completed and verified (November 30, 2026)

The user ran the prepared notebook in Colab and supplied `cifar10_synthetic_long15.zip`. All six runs completed 15 epochs on a Tesla T4. We extended training to check whether the earlier short run missed later learning; we preserved its fixed split and revised 100-image synthetic selection. Verification and numerical figures are recorded in `results/synthetic_long15/`; checkpoints and generated image examples remain outside Git.

Best-validation scores for seeds 42/43/44 were 56.6/57.1/55.9% real-only and 56.0/56.2/57.4% mixed. Both means are 56.53%; sample SDs are 0.60 and 0.76 points. Paired mean change is 0.00 points (sample SD 1.31). This supports no observed average gain for this particular synthetic addition, not statistical equivalence or a universal negative claim. Final-epoch means were 55.27% versus 53.73%; the presentation labels best-checkpoint scores and notes overfitting. These remain validation results; no official test evaluation or amount/selection sweep has run.

The local audit checked ZIP integrity, all six histories, matching initialization within seeds, frozen split/selection hashes, update counts, checkpoint presence, confusion matrices and recalculated statistics. Runtime logs report checkpoint reload verification; local verification did not independently load models. The updated presentation notes and outline now lead with this completed follow-up. No additional training is needed for the immediate presentation; broader study comparisons remain future work.

### D29 — Presentation 2 updated in the existing PowerPoint (November 30, 2026)

At the user’s request, edited the existing `Downloads/Can_Fake_Images_Improve_Real_Models.pptx` instead of asking the team to copy slide text. Preserve an original backup under ignored `data/presentation1_original.pptx`. The final 14-slide deck keeps the Alfred University theme and includes generation/review examples, historical and current accuracy plots, learning curves, and notes for every slide. Suggested speaker assignments and timing targets support a 15–20 minute two-person talk, with Q&A preparation in the final notes.

Lead with the completed paired CIFAR-10 pilot and accurately label the broader amount/selection sweep as unfinished. Explain scope changes from Presentation 1, metric definitions, baseline, controls, results, negative findings, validation-based checkpoint selection and concrete remaining experiments. Keep Hasib’s responsible-reviewer role and the recorded support attribution accurate. Verified the saved PowerPoint’s 14 slides, 14 note parts, four embedded figures and package integrity, and visually inspected PowerPoint’s rendered slides. Slide 11 was shortened to remove crowding. Finished deck and audit copies remain under ignored `data/`, outside Git; project decision notes record the rationale.

### D30 — Comparison table and dedicated Q&A slide (November 30, 2026)

At the user’s request, edited the currently open, renamed PowerPoint `Presentation 2` in place. Replaced slide 2’s bullet list with an editable three-column table comparing the Presentation 1 plan with completed work across focus, synthetic data, training, evaluation and evidence. This makes the scope changes easier to explain while retaining the reasons in the speaker notes. Added slide 15, `Questions & Answers`, with a closing message and both presenters’ names. Its notes contain ten likely questions and accurate answers, with a five-minute Q&A target for both presenters. PowerPoint showed Saved, and both changed slides were visually checked. These edits apply to the currently open Presentation 2, not a claim that the earlier Downloads copy was also updated.

### D31 — Restore slide 2 bullet format (November 30, 2026)

The user preferred the original slide 2 explanation over the comparison table. Removed the table from the open `Presentation 2` and restored the five original bullet points covering original scope, completed scope, repeated/longer training, validation versus test use, and the reason for narrowing the experiment. Adjusted paragraph spacing and removed an unused title placeholder so the slide fits cleanly. PowerPoint showed Saved and the restored slide was visually checked. The separate Q&A slide remains.

### D32 — Equal seven-slide speaking blocks (November 30, 2026)

The user assigned the first seven project slides to the first presenter and the last seven to Hasib. Updated the open Presentation 2’s speaker-note headers and slide speaker labels accordingly: slides 1–7 first presenter, slides 8–14 Hasib. The separate slide 15 Q&A remains assigned to both. Only presentation delivery assignments changed; Hasib’s responsible-reviewer role and proposed project-work responsibilities remain unchanged. PowerPoint showed Saved; changed note headers and visible speaker labels were checked.

### D33 — Fixed-total replacement study after presentation feedback (December 1, 2026)

The user reported feedback requiring a constant total of 5,000 training images and increasing the synthetic share while keeping epochs unchanged. Adopt replacement as the next primary study: real count = 5,000 minus synthetic count. This changes the research question from whether added generated data helps to whether generated data can replace real examples at a fixed training-set size. It also matches batches and optimizer updates across conditions when batch size, epochs and loader settings match.

Proposed initial levels are 0/100/250/500 synthetic images, with 5,000/4,900/4,750/4,500 real images. These levels are an assistant-proposed starting sweep, not a user-specified final range. Keep 500 total training images per class. Use one frozen per-class ordering of the allowed real training indices so retained real sets shrink in a nested manner, and nested synthetic sets grow. At equal synthetic counts, selection-strategy comparisons must reuse the exact same retained real images. Keep validation entirely real, unchanged and disjoint from every training subset.

Proposed fixed duration is 15 epochs, preserving the latest training budget without treating epochs as an experimental variable. The user specified equal duration but did not specify the number. Fix this before execution. With batch size 64, drop_last=False and one optimizer step per batch, all 5,000-image arms receive 79 updates per epoch and 1,185 over 15 epochs. Paired training seeds remain 42/43/44. Start every run from scratch with matching within-seed initial weights and fresh optimizers; do not continue a trained model across synthetic ratios.

Record real/synthetic counts and fractions, exact selected IDs/hashes, epoch count, update count, training seed, per-epoch logs, fixed-final-epoch validation accuracy, best-checkpoint accuracy/epoch, validation loss, per-class counts/confusion matrices, software/device and time. Use the predeclared fixed-final-epoch score as the main duration-matched comparison, with best-checkpoint scores labeled as secondary. Summarize per-seed scores, paired differences, mean and sample SD. The official test set remains untouched until final protocol choices are fixed.

No replacement results have run yet. Historical scores from 5,000 real plus 100 synthetic (5,100 total) cannot stand in for a 4,900-real-plus-100-synthetic result. The larger reviewed pool is still needed for 250/500-image levels. The new replacement notebook is prepared and locally verified; the older additive amount notebook is historical. See `results/FIXED_TOTAL_PROTOCOL.md` for the protocol and results-table fields.

### D34 — Retain Stable Diffusion and implement replacement training (December 2, 2026)

The user chose to retain Stable Diffusion 1.5 and proceed with the fixed-total study. Retaining the working generator keeps generator choice out of the ratio comparison; it is not a claim that Stable Diffusion is superior to Qwen-Image. Use the documented initial counts 0/100/250/500 and 15 fixed epochs, three paired seeds, and separate historical additive results. The current 100-image dataset can support a clearly labeled 0/100 replacement pilot; a larger reviewed pool is required for 250/500. A pool change defines a new experiment and requires all conditions to run together.

Implementation plan (inline in the existing feature branch; preserve unrelated edits):
- [x] Add a standard-library real-subset helper and tests for fixed 5,000 totals, per-class balance, deterministic nesting, no validation overlap, invalid counts and duplicates. Embed the identical helper in Colab to avoid repository imports.
- [x] Create a new replacement notebook from the verified 15-epoch training recipe, with frozen image/real-subset hashes, correct replacement counts, equal update assertions, final and best checkpoints/confusion matrices, fixed-final-epoch primary analysis, CSV/JSON and ratio plots. Preserve previous notebooks and results.
- [x] Compile and exercise the dataset/analysis paths locally with fixtures, run the existing test suite, and create an ignored self-contained 0/100 ready notebook using the reviewed ZIP. GPU training remains uncompleted until an actual run is exported and verified.


Preparation verified December 2: all nine unit tests pass. Both replacement notebooks compile. Local execution checked the official CIFAR labels/split, actual reviewed 100-image ZIP and hashes, nested balanced real subsets, rejected source-hash changes, and the full analysis/export path using disposable fixtures. Fixture scores are not experimental results. No local GPU training was performed.

Files: `scripts/make_replacement_split.py` selects real subsets; `tests/test_replacement_split.py` checks the selection rules; `notebooks/cifar10_replacement.ipynb` runs the full fixed-total study once a larger frozen reviewed pool is available. Ignored `data/cifar10_replacement_pilot_READY.ipynb` embeds the existing reviewed 100-image ZIP for a fresh six-run 0/100 pilot in Colab. Runtime checkpoints and result ZIPs are ignored; retain small verified logs and figures after execution. The pilot was uploaded to Colab at https://colab.research.google.com/drive/1IlkrwWelExDTKVsq32LOAciEdImQGCuP . Execution status must be verified separately before reporting scores.

Colab launch status December 2: uploaded the self-contained pilot and requested Run all on T4. Allocation remained pending after a reload/retry; Manage sessions reported "Runtime disconnected — No active sessions." The notebook is saved and open, but no training cell has executed. This is a runtime connection blocker, not a completed experiment.

### D35 — Supplementary image review (December 2, 2026)

At the user’s request, re-inspected all 100 frozen 32-pixel synthetic training images and six borderline originals. Recorded 73 retain and 27 retain-with-caution judgments in `results/image_review_2026_12_02/review.csv`, with reasons and image hashes. No definite wrong-class rejection was identified. Preserve the frozen pilot rather than silently changing data used in past or queued runs; small subjects/crops should be filtered more strictly when a new pool is prepared. A caution is not a strict quality-pass. No larger pool was available to review. See the review README for scope and limitations.

### D36 — Verified replacement pilot and larger-pool launch (December 2, 2026)

The previously queued Colab pilot completed and downloaded `cifar10_replacement_100_20261203_024901.zip` (UTC run ID; December 2 locally). Verified CRC, all frozen manifests/protocol hashes, six 15-epoch metric histories, exact 5,000-image/1,185-update budgets, paired initialization, 12 confusion matrices, CSV scores and independently recomputed means/sample SD. Small records/figures are preserved under `results/replacement_pilot100/`; weights remain in Downloads. Final mean accuracy is 55.27% real-only versus 54.03% replacement (paired −1.23 points); best-checkpoint secondary means 56.53% versus 56.07%. Preserve the negative/mixed seed outcomes.

Proceed with the prepared larger Stable Diffusion pool for the fixed-total ratio sweep. The generation notebook is uploaded at https://colab.research.google.com/drive/1i-yjY0D61Np6Es-SWFDXocBa0bBpTsTz . Colab initially blocked it with too many sessions. The user explicitly approved ending only the completed replacement pilot runtime after its exported results were verified; the session termination was requested. Generation completion and review must be verified separately.

Generation startup update: the completed pilot session ended with user approval. A new T4 session was allocated; after reconnecting and requesting Run all, the pinned library cell and task/settings cell completed. GPU reports Tesla T4 and planned task counts are 100 per class (1,000 total). Model loading began. New candidate generation, downloads and review are not yet verified.

Verified live generation progress: `POOL_PROGRESS: 4/1000; airplane 4/100; elapsed 0.3 min` in the new T4 runtime. Stable Diffusion model loading completed and the generation cell is running. This confirms startup only, not a completed pool or reviewed selection. Leave the Colab session running and preserve each class ZIP as it downloads.

### D37 — Continue the larger-pool review and replacement study (December 2, 2026)

The user requested continuing the synthetic-data comparison. Last confirmed Colab state: 600/1,000 attempted, six class ZIPs ready (airplane, automobile, bird, cat, deer, dog), elapsed 48.5 minutes. Saved counts were 100 per completed class except deer 99, with one safety-filtered attempt. These are runtime observations, not locally verified files or completed review.

No `synthetic_pool_v3*.zip` was found in Downloads during the check. Colab displayed pending Downloading messages; a file-pane Download action did not yet produce a local archive. Attempted a page-only refresh to recover the download connection, but native Chrome control repeatedly reported app changes/timeouts at the Reload prompt. Asked the user to click Reload and leave the generation notebook visible. Do not restart or terminate the running generation kernel, regenerate completed classes, or mark this pool reviewed before the actual files are available.

Continue with the same fixed-total 0/100/250/500 sweep at 15 epochs and seeds 42/43/44. A decrease is an outcome to report, not a reason to change the predeclared recipe after seeing scores. Review new images for class validity and useful class identity at 32 pixels before freezing balanced subsets; archive all rejections and reasons. Full new-pool training remains unrun.

D37 progress: the manually requested airplane ZIP reached Downloads. Verified its CRC and all 200 original/training image hashes/dimensions. Reviewed all five paired contact sheets: 100 class-valid, 70 quality pass, 30 quality fail with per-image reasons. Recorded `results/synthetic_pool_v3/airplane_quality_review.csv` and summary. No selected training pool is frozen; other classes/download recovery remain pending.

D37 recovery update: after the user refreshed Colab, downloaded and verified eight class ZIPs. Reviewed 800 attempt rows (798 generated images; two safety-filtered), yielding 616 quality-passing candidates. Counts by class: airplane 70, automobile 86, bird 81, cat 87, deer 63, dog 82, frog 73, horse 74. Per-class CSVs/reasons and partial combined review are under `results/synthetic_pool_v3/`. Ship/truck/master audit and full training remain pending. No pool selection has been frozen.

### D38 — Resume final pool review (December 9, 2026)

Resumed the authorized fixed-total ratio study. Completed ship review from all five paired contact sheets and inspected `v3_08_ship_002` at full resolution. Verified ZIP CRC and all 200 original/training image hashes, RGB dimensions and archive hash. Recorded 72 quality passes and 28 failures, preserving the existing review rules and source files. No training selection is frozen until the truck class and final master audit are recovered and verified. Keep the predeclared 0/100/250/500 counts, 15 epochs and seeds 42/43/44.

### D39 — Recover the missing truck class (December 9, 2026)

Saved Colab output confirms all 1,000 original attempts finished, including 100 truck images, but Manage sessions reports no active sessions and the truck/master audit ZIPs are absent locally. Nine downloaded classes are preserved. Prepared ignored `data/generate_truck_recovery_READY.ipynb` to regenerate only the 100 planned truck task records; verified exact prompt/seed/ID equality against the original saved configuration. Keep revision, steps, guidance, resolutions and requested batch size fixed, preserve the safety checker, and record new runtime package/device versions. This is a separate recovery execution, not a claim of pixel-identical reproduction. Reconstruct a clearly labeled combined audit from the verified class archives and recovery audit; do not claim the original master audit was recovered. Full ratio training must wait for truck review and a newly frozen complete selection.

D39 execution update: uploaded recovery notebook to https://colab.research.google.com/drive/1aZLP6XZTGObxJak7WZWrvW2jMs0HEiJC and requested Run all. A T4 runtime connected and the library installation cell started. Refreshed nine-class audit: 900 review rows, 898 generated images, 688 quality passes, no exact duplicate RGB pixel arrays. Truck recovery generation/download/review remains pending; no new training score is claimed.

### D40 — Complete pool review and freeze the fixed-total sweep (December 9, 2026)

The truck recovery completed 100/100 attempts in about seven minutes. Both downloaded ZIPs pass CRC; the audit manifest agrees with the class ZIP and its export hash. Verified all 200 truck original/training PNG hashes and RGB dimensions. Viewed all five paired original/actual-32-pixel contact sheets. Recorded 54 quality passes and 46 exclusions with individual reasons (cropping, small subjects, multiple vehicles or uncertain class). Responsible project reviewer is Hasib; actual visual inspection and records were prepared by Codex. This does not record an independent human review.

Reconstructed the combined manifest from the nine original downloaded class archives plus the separately generated truck archive. The original master audit was not recovered. All 1,000 attempt IDs/seeds are unique; 998 images were generated and two safety-filtered. All image bytes/hashes/dimensions and archive CRCs were rechecked. No exact duplicate 32-pixel RGB arrays were found; near duplicates were not assessed. There are 742 quality passes: airplane 70, automobile 86, bird 81, cat 87, deer 63, dog 82, frog 73, horse 74, ship 72, truck 54. Preserve all rejected records. Recovery used Pillow 13.0.0 instead of 11.3.0; other recorded packages and generation settings match. Document this difference rather than claim identical reproduction.

Used the existing selection helper to freeze nested balanced quality sets of 100, 250 and 500 images (10, 25 and 50 per class). Seed 42 shuffles quality-passing candidates within each class before selecting the nested sets. An independent class-valid random 500-image selection is packaged for a possible later selection comparison; it is not a fifth arm in this amount experiment. Frozen experiment manifest SHA-256: `74c6548e7e7d88fcd085ba1fca055e8c44af5212d4dc01652cee65ebe2d1ee5e`. Dataset ZIP SHA-256: `e44a81fca1ce2a93417d6e0167166ffc491b1ea5377cfd00e7214610e62428ee`. Small manifests/review/provenance are in `results/synthetic_pool_v3/` and `results/amount_selection_v3/`; image archives remain ignored under `data/`.

Pinned this source hash in `notebooks/cifar10_replacement.ipynb` so an accidental different selection stops before training. Prepared ignored `data/cifar10_replacement_pool_READY.ipynb`, embedding the verified dataset ZIP to avoid another manual archive upload. All code cells compile. The planned comparison is 5,000+0 / 4,900+100 / 4,750+250 / 4,500+500 real+synthetic images; each arm has 5,000 total, 500 per class, 15 epochs, 1,185 Adam updates and seeds 42/43/44. Run all 12 models fresh on this newly frozen pool; do not mix older pilot runs into its results. Final-epoch validation accuracy remains primary. Full-pool training has not started and no new accuracy is claimed.

### D41 — Launch the full fixed-total training sweep (December 10, 2026)

Uploaded the self-contained reviewed-pool notebook to https://colab.research.google.com/drive/1QdsQcTcdiRGJVxND6P-aCJ0kLmxUUlPe . Keep 12 fresh models (four synthetic counts, three seeds), 15 epochs and 5,000 total images per run. Preserve all epoch logs, final/best checkpoints, confusion matrices and per-seed scores; independently verify the downloaded export before reporting results. `results/amount_selection_v3/training_status.json` tracks execution state and `results/EVIDENCE_INDEX.md` links earlier stages for the final report. Upload alone does not establish training completion.

D41 runtime update: a second GPU session was blocked by the Colab session limit. Reused the existing completed truck-recovery GPU session without terminating it. Uploaded `cifar10_replacement_pool_READY.ipynb` to temporary session storage, added a launcher cell that executes only its code cells in a separate namespace, and observed CUDA startup plus verified embedded dataset hash. The generation cells were not rerun. The standalone training notebook remains saved in Drive; live execution is in the recovery notebook URL from D39. This avoids another allocation and keeps the same frozen training protocol. Completion/results remain subject to export verification.

### D42 — Full fixed-total sweep completed and verified (December 10, 2026)

All 12 models completed successfully, with 180 epoch logs and 24 final/best checkpoints. The official CIFAR download took about 10 minutes 37 seconds; each model's recorded training loop took about 25–26 seconds. The result ZIP downloaded as `cifar10_replacement_500_20261210_050620.zip` and has SHA-256 `ee67ebbc31de75be973eeeb0a0eb5d91e2b32d88ee6c8e34ebec54d0d893f345`. Full weights remain in Downloads; small logs, manifests, confusion matrices, figures and summaries are preserved in `results/replacement_pool_v3/`.

Independently verified archive CRC, frozen source/split/protocol hashes, 12 complete runs, 15 logged epochs and 1,185 optimizer updates each, matched initial weights within seeds and distinct weights across seeds. Recomputed all final/best confusion-matrix accuracies, CSV scores, means, sample SD and paired differences. Reconstructed retained real subsets from the MD5-verified official CIFAR labels, confirming exact selected indices, class balance and zero validation overlap. Colab reloaded/evaluated all checkpoints; local verification checked their archive presence/hashes and diagnostic outputs, without a second local Torch forward pass. `verification.json` records evidence; `verify_results.py` allows repeating the ZIP checks.

Primary final-epoch means (sample SD): 5,000 real/0 synthetic = 55.27% (1.10 points); 4,900/100 = 54.67% (1.08); 4,750/250 = 55.70% (1.31); 4,500/500 = 54.53% (0.55). Paired mean changes are −0.60, +0.43 and −0.73 percentage points respectively. At 250, all three paired final-epoch changes were positive (+0.7/+0.3/+0.3 points), but small. The secondary best-checkpoint means were 56.53%, 55.83%, 56.10%, 55.33%; every synthetic condition was below real-only on that secondary metric. Preserve both metrics and all seeds. More synthetic data did not steadily improve performance; do not describe this as a general advantage or a proven optimal ratio.

The amount sweep is complete. The random-500 selection is packaged but untrained, so a quality-versus-random comparison remains future work. One split/pool, three seeds, subjective review, unassessed near duplicates and the recorded truck-recovery package difference remain limitations. Official-test performance is unknown. `results/EVIDENCE_INDEX.md` links all earlier project stages for compiling the final report. No new commit or push was performed during this execution.
