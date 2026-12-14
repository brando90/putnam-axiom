"""Merge a LoRA adapter into its base (Eric's merge_and_unload path, fp16) -> save to --dst (our workspace only). --adapter none => copy base only (not needed; base scored by hub name)."""
import argparse, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
ap = argparse.ArgumentParser(); ap.add_argument("--base", required=True); ap.add_argument("--adapter", required=True); ap.add_argument("--dst", required=True)
a = ap.parse_args()
m = AutoModelForCausalLM.from_pretrained(a.base, torch_dtype=torch.float16, low_cpu_mem_usage=True)
m = PeftModel.from_pretrained(m, a.adapter).merge_and_unload()
m.save_pretrained(a.dst, safe_serialization=True); AutoTokenizer.from_pretrained(a.base).save_pretrained(a.dst)
print("merged ->", a.dst)
