"""L3: is the LR-0 adapter an exact no-op? LoRA delta = B@A*scale; B is initialised to 0, so B==0 everywhere => exact identity."""
import sys, json
from safetensors.torch import load_file
d=load_file(sys.argv[1]); B=[k for k in d if 'lora_B' in k]; A=[k for k in d if 'lora_A' in k]
print(json.dumps({'n_tensors':len(d),'n_lora_B':len(B),'n_lora_A':len(A),'max_abs_lora_B':max(d[k].abs().max().item() for k in B),'max_abs_lora_A':max(d[k].abs().max().item() for k in A)}))
