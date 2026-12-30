#!/bin/bash
# Smoke test: every arch x both datasets for 2 epochs on a tiny subset, to prove the pipeline end-to-end.
# Run interactively on a dev GPU slice:  srun -p dev --gres=gpu:1 -c 4 --mem=24G -t 00:40:00 bash sbatch_smoke.sh
W=/scratch/groups/sanmi/brando9/at4594
PY=/home/users/brando9/venvs/main/bin/python
cd $W/code
for arch in ${ARCHS:-alexnet vgg11_bn resnet18 resnet50 densenet121 mobilenet_v3_large efficientnet_b0 convnext_tiny vit_s8}; do
  for ds in ${DATASETS:-imagenet100 places100}; do
    $PY train.py --arch $arch --dataset $ds --seed 0 --epochs ${EPOCHS:-2} --ntrain_per_class ${NPC:-30} --ntest_cap ${NTEST:-1000} --bs ${BS:-128} --data_dir $W/data --out $W/smoke 2>&1 | grep -E "RESULT|Error|error|Traceback|epoch" 
  done
done
