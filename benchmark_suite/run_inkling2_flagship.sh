#!/usr/bin/env bash
set -euo pipefail

export HF_HOME=/home/c4r33u19/.cache/huggingface
export OMP_NUM_THREADS=4
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

REPO=/mnt/nvme/emobench/humaneness-long/longform-storytree
VENV=/home/c4r33u19/.venvs/hsb-train/bin
OUT_DIR="$REPO/runs/inkling2_mini_flagship"
mkdir -p "$OUT_DIR"

echo "=================================================================="
echo "[STORYTREE-MMB48 INKLING-2-MINI FLAGSHIP] Armed at $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
echo "=================================================================="

if [[ "${1:-}" == "--wait-for-gpu" ]]; then
  echo "[QUEUE] Waiting cleanly for active HSB Inkling-2-Mini pipeline / GPU VRAM (<4000 MiB used on GPU 0 & 1)..."
  while true; do
    if pgrep -f "run_inkling2_full_pipeline.sh" >/dev/null 2>&1 || \
       pgrep -f "eval_inkling2_judge.py" >/dev/null 2>&1 || \
       pgrep -f "train_inkling2_sft.py" >/dev/null 2>&1 || \
       pgrep -f "train_inkling2_dpo.py" >/dev/null 2>&1; then
      sleep 60
      continue
    fi
    MAX_USED=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | sort -nr | head -n1)
    if [[ "${MAX_USED:-99999}" -lt 4000 ]]; then
      break
    fi
    sleep 60
  done
  sleep 10
  echo "[QUEUE] Both RTX 3090 GPUs free at $(date -u '+%Y-%m-%d %H:%M:%S UTC')! Launching benchmark..."
fi

cd "$REPO"
PYTHONPATH="$REPO:/mnt/nvme/emobench" "$VENV/python" benchmark_suite/balanced_runner.py \
  --stories ashen_covenant w63_loss_function 06_hotel_paradiso_84 \
  --gpus 0 1 \
  --modes single_pass agentic_scratchpad \
  --tracks track_a track_b \
  --single-pass-token-limit 75000 \
  --mmb-after-rounds 3 \
  --mmb-max-candidates 3 \
  --out-dir "$OUT_DIR" \
  2>&1 | tee -a "$OUT_DIR/run.log"

echo "=================================================================="
echo "[STORYTREE-MMB48 INKLING-2-MINI FLAGSHIP] COMPLETE at $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
echo "=================================================================="
