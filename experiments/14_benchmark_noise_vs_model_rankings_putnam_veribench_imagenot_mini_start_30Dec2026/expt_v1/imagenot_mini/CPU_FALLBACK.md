# ImageNot-mini-CPU (further-reduced CPU fallback)

Status: LAUNCHED 2026-12-30 ~12:28 (Sherlock clock). This is a FURTHER-REDUCED variant of ImageNot-mini, run because the Sherlock
gpu partition is at the 100-job QOS cap. It is NOT the GPU recipe; report it as "ImageNot-mini-CPU (32px, 400 img/class, 16 epochs)".
The GPU path (train.py, sbatch_array.sh, submit_next.sh, manifest.txt, results/) is untouched and still the main plan.

## Files (code mirror: /scratch/groups/sanmi/brando9/at4594/code/)
- train_cpu.py          CPU trainer; imports build/RECIPE/COMMON/gpu_aug from train.py (so per-arch optimizer, lr, wd, label smoothing,
                        warmup+cosine, RRC+flip aug, grad-clip for AdamW are identical to the GPU recipe). Same JSON + npz schema.
- sbatch_cpu_array.sh   the array (job name inm_cpu, partition normal, 8 cpus, 16G, 03:00:00, nice 100, requeue)
- manifest_cpu.txt      60 lines = 10 archs x 2 datasets x 3 seeds (heaviest archs first)
- sbatch_cpu_time.sh    the 1-epoch timing job used for calibration
- collect_cpu.sh        fetch results_cpu/ through the bridge; pack_results.py got optional args (WORK RESULTS_SUBDIR BUNDLE_SUBDIR)
- results: /scratch/groups/sanmi/brando9/at4594/results_cpu/   logs: .../logs/cpu_<jobid>_<task>.out

## Recipe actually used (identical for all 10 archs and both datasets)
- Resolution 32px: 2x2 average pooling of the stored 64px uint8 arrays (train and test), rounded back to uint8. (GPU: 64px)
- Train subset: 400 images per class = 40,000 train images (GPU: 650/class = 65,000). Chosen with a fixed RNG (seed 12345) per class,
  so the SAME indices are used for every arch and seed. Test set: the full 100/class = 10,000 images, same order as the npz,
  so test_labels_{ds}.npy and aggregate_rank.py work unchanged.
- Epochs 16 (GPU: 30), batch 256, 2 warmup epochs then cosine to 0 per iteration, label smoothing 0.1, nesterov momentum 0.9 (SGD archs),
  AdamW betas (0.9, 0.999) + grad-clip 1.0 for convnext_tiny/vit_s8, no wd on 1-d params for AdamW archs.
- Per-arch optimizer/lr/wd = RECIPE in train.py: alexnet sgd 0.01/1e-4; vgg11_bn sgd 0.01/1e-4; resnet18 sgd 0.1/1e-4; resnet50 sgd 0.1/1e-4;
  densenet121 sgd 0.1/1e-4; googlenet sgd 0.05/1e-4; mobilenet_v3_large sgd 0.1/4e-5; efficientnet_b0 sgd 0.1/4e-5;
  convnext_tiny adamw 1e-3/0.05; vit_s8 adamw 1e-3/0.05.
- fp32 on CPU (no autocast), channels_last, torch threads = SLURM_CPUS_PER_TASK (8), whole dataset in RAM, final-epoch model evaluated.
- Widths: UNCHANGED (all models full width as in train.py). Architecture adaptations at 32px (only shape-dependent heads):
  vgg11_bn avgpool 1x1 + Linear(512,4096) (32px -> 1x1 after 5 pools); vit_s8 image_size=32, patch 8 -> 16 tokens (GPU: 64px, 64 tokens);
  all other stems are exactly the GPU ones (stride-1 stems from train.build; adaptive pooling handles the smaller maps).
- Constraint: nodes of CPU_GEN SKX/SIE/MLN/RME/GEN (Skylake 5118 and AMD EPYC); the slow Broadwell E5-2640v4 nodes are excluded.

## Deviations from the GPU recipe (all archs and both datasets alike)
32px not 64px; 400 not 650 train images/class; 16 not 30 epochs; fp32 CPU not bf16/fp16 GPU; vgg11_bn head and vit_s8 token count adapted
to 32px; googlenet added (10 archs; GPU manifest has 9). Absolute accuracies are therefore much lower than the GPU variant;
only rankings and their agreement across the two datasets are meaningful, and ranks of near-tied archs are noisier.

## Measured seconds per epoch (calibration, 400/class numbers are 400/300 x the 300/class timing)
Timing run: imagenet100, 300 img/class (30,000 images), 32px, 1 epoch, 8 cpus, job 57506100 (16-cpu comparison jobs 57506101).
8 cpus, s/epoch at 300/class (host): alexnet 121 (Broadwell E5-2640v4), vgg11_bn 55 (EPYC 8224P), resnet18 45 (EPYC 8224P),
googlenet 89 (Skylake 5118), efficientnet_b0 137 (SKX), densenet121 195 (SKX), mobilenet_v3_large 184 (SKX), vit_s8 216 (SKX),
resnet50 234 (SKX), convnext_tiny 284 (SKX).
16 cpus: resnet18 60 (SKX), vit_s8 192 (EPYC 7543), densenet121 527 (SKX; node shared with another job) -> no gain from 16 cpus, so 8 cpus per task.
Speed depends strongly on the node: in the real array mobilenet_v3_large measured 65-80 s/epoch at 400/class on AMD nodes (vs 184 s at 300/class on SKX).
Worst case estimate on SKX at 400/class x 16 epochs: convnext_tiny 284*4/3*16 = ~6,000 s (~1.7 h) < 3 h limit.
(Final per-run wall times: see results_cpu/*.json -> wall_seconds, epoch_log[].sec.)

## Jobs
- Timing: 57506100 (8 cpus, array 1-10), 57506101 (16 cpus, tasks 3,5,10); smoke of the pack/aggregate path: 57506846 (results in smoke_cpu/, not real).
- Main array: 57506767, tasks 1-60 (inm_cpu).  Order: convnext_tiny, vit_s8, resnet50, densenet121, mobilenet_v3_large, efficientnet_b0,
  googlenet, alexnet, vgg11_bn, resnet18; each x {imagenet100, places100} x seeds 0,1,2 (line number = task id).
- Expected finish: all 60 tasks started within ~3 minutes of submission (12:28-12:31); slowest runs (convnext_tiny/resnet50/vit_s8) ~1-1.7 h,
  so the whole array should be done by ~14:15 Sherlock time (latest ~15:30 if some tasks land on slow/shared nodes). Requeue is on; a requeued task
  restarts that run from scratch (no checkpoints).
- Monitor:  python3 /var/lib/agent/notes/tools/sherlock_bridge.py exec 'bash /scratch/groups/sanmi/brando9/at4594/code/poll_main.sh 57506767'
            (one line per task: arch, dataset, seed, host, epochs done, last epoch seconds)

## Collect and aggregate (from this directory)
    bash collect_cpu.sh /var/lib/agent/scratch/AT-4594/exp14/expt_v1/imagenot_mini/collected_cpu
    /home/agent/.venvs/exp/bin/python aggregate_rank.py --results collected_cpu/bundle_cpu --out collected_cpu/analysis_cpu
(collect_cpu.sh packs results_cpu/ -> bundle_cpu/ on Sherlock, splits to <=900 kB parts, gets them, untars. aggregate_rank.py is unchanged:
it already takes --results; it uses archs present for BOTH datasets and may be run on partial results, e.g. when >=3 archs are done.)
After all runs: check that every run has "diverged": false, and report with the label "ImageNot-mini-CPU (32px, 400/class, 16 ep)".

## Checks done
- train_cpu.py ran for all 10 archs (1-epoch timing jobs) and 3 archs x 2 datasets (smoke 57506846, 1 epoch, 40/class); json+npz written.
- smoke_cpu/ -> pack_results.py (new optional args) -> bundle -> aggregate_rank.py (unchanged) ran end to end (local copy in smoke_cpu_collected/; smoke numbers are meaningless).
- First epochs of the real array at 12:39: s/epoch convnext_tiny 253-308, resnet50 321, vit_s8 190, densenet121 165-175, mobilenet_v3_large 65, googlenet 60-83,
  efficientnet_b0 150-200 (task 31 outlier 511 s on sh03-01n03; if it stays there it ends ~2.3 h, still < 3 h), alexnet 130, vgg11_bn 138.
- Watch for: any task hitting the 03:00:00 limit (it would be requeued and restart from scratch); check with
  `sacct -j 57506767 -X -o JobID,State,Elapsed` and fix by resubmitting only that task id: `cd $W/code && sbatch --array=<id> -t 05:00:00 sbatch_cpu_array.sh`.
