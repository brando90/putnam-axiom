"""Extract tokenize() and LossCollator verbatim from a train_sft.py and run them on real rows with the real tokenizer."""
import sys, ast, json, textwrap, types
from transformers import AutoTokenizer, DataCollatorForLanguageModeling
src_path, data = sys.argv[1], sys.argv[2]
sys.path.insert(0, str(__import__("pathlib").Path(src_path).parent))
import importlib.util
spec_ = importlib.util.spec_from_file_location("tsft", src_path); T = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(T)
from loss_mask import split_prefix
src = open(src_path).read(); tree = ast.parse(src)
fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "run_training")
pieces = [n for n in fn.body if (isinstance(n, ast.FunctionDef) and n.name == "tokenize") or (isinstance(n, ast.ClassDef) and n.name == "LossCollator")]
code = "\n".join(ast.get_source_segment(src, n) for n in pieces)
tok = AutoTokenizer.from_pretrained("deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
if tok.pad_token is None: tok.pad_token = tok.eos_token
g = {"tokenizer": tok, "spec": {"loss": "prompt_masked"}, "args": types.SimpleNamespace(max_length=2003), "split_prefix": split_prefix,
     "base_collator": DataCollatorForLanguageModeling(tokenizer=tok, mlm=False)}
exec(code, g)
rows = json.load(open(data))[:40]
texts = [T.prompt(r) for r in rows]
enc = g["tokenize"]({"text": texts})
coll = g["LossCollator"](masked=True)
bad, ok, ex = 0, 0, None
for i in range(0, len(texts), 2):
    feats = [{k: enc[k][j] for k in enc} for j in range(i, min(i + 2, len(texts)))]
    pls = [f["prefix_len"] for f in feats]
    try:
        b = coll(feats)
    except RuntimeError as e:
        print("collator raised:", e); bad += 1; continue
    for r, pl in enumerate(pls):
        start = int((b["attention_mask"][r] == 0).sum())
        prompt_sup = int((b["labels"][r, start:start + pl] != -100).sum())
        bad += prompt_sup > 0; ok += prompt_sup == 0
        if ex is None:
            lab = b["labels"][r]; first = int((lab != -100).nonzero()[0])
            ex = {"masked_tail": tok.decode(b["input_ids"][r][first - 3:first]), "first_supervised": tok.decode(b["input_ids"][r][first:first + 3]), "n_supervised": int((lab != -100).sum()), "real": int(b["attention_mask"][r].sum()), "prefix": pl}
print(json.dumps({"file": src_path, "rows_prompt_fully_masked": ok, "rows_bad": bad, "example": ex}))
