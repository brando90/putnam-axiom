"""A10: build two 4-shot task dirs for the harness-version arms. Read-only sources:
 pre  = lm-evaluation-harness(emxia18 fork) @157ba840 lm_eval/tasks/putnam_axiom (extracted copy in $W/tmp/h157)
 post = src/lm_evaluation_harness/tasks/putnam_axiom @ putnam-axiom 4137e44 (current post-fix harness)
Only edits: task names prefixed (hpre_/hpost_), data source -> local v4 JSON (same bytes as Eric's), VAR_INDEX env pin for pre.
The post-fix code keeps its variation==1 filter (as shipped)."""
import os, re, shutil, sys
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
V4 = "putnam-axiom/data/Putnam-AXIOM_Variations_v4"
def build(src, dst, pre):
    shutil.rmtree(dst, ignore_errors=True); os.makedirs(dst)
    P = "hpre_" if pre == "pre" else "hpost_"
    for f in ["putnam_axiom_original.yaml", "putnam_axiom_variations_org.yaml", "putnam_axiom_variations.yaml", "utils.py"]:
        t = open(f"{src}/{f}").read()
        if f.endswith(".yaml"):
            t = re.sub(r"(?m)^task: putnam_axiom", "task: " + P + "putnam_axiom", t)
            t = t.replace("include: putnam_axiom_original.yaml", f"include: {P}putnam_axiom_original.yaml")
            t = re.sub(r"(?m)^dataset_path: .*$", "dataset_path: json", t)
            t = re.sub(r"(?m)^dataset_name: .*\n", "", t)
            t = re.sub(r"(?m)^test_split: .*$", "test_split: train", t)
            t = re.sub(r"(?m)^dataset_kwargs:\n  (trust_remote_code|data_files): .*\n(  data_files: .*\n)?", "", t)
            t = re.sub(r"(?m)^  data_files: .*\n?", "", t)
            if f == "putnam_axiom_original.yaml":
                t = re.sub(r"(?m)^dataset_kwargs:\s*$\n?", "", t)
                t = t.rstrip("\n") + f"\ndataset_kwargs:\n  data_files: putnam-axiom/data/Putnam_AXIOM_Original_v3.json\n"
            elif f == "putnam_axiom_variations_org.yaml":
                t = t.rstrip("\n") + f"\ndataset_kwargs:\n  data_files: {V4}/original.json\n"
            elif f == "putnam_axiom_variations.yaml":
                t = t.rstrip("\n") + f"\ndataset_kwargs:\n  data_files: {V4}/test.json\n"
        else:
            if pre == "pre":
                t = t.replace("index = np.random.randint(0, 5) + 1", "index = np.random.randint(0, 5) + 1\n    if os.environ.get('VAR_INDEX'): index = int(os.environ['VAR_INDEX'])  # A10 pin")
                t = "import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n" + t
                t = t.replace("from lm_eval.utils import eval_logger", "import logging; eval_logger = logging.getLogger(__name__)")
                t = t.replace("from lm_eval.tasks.minerva_math.utils import *", "from minerva_utils_jan25 import *")
        t = t.replace("dataset_kwargs:\ndataset_kwargs:", "dataset_kwargs:")
        open(f"{dst}/{P}{f}" if f.endswith(".yaml") else f"{dst}/{f}", "w").write(t)
build(f"{W}/tmp/h157", f"{W}/a10/tasks_pre", "pre")
build(f"{W}/putnam-axiom/src/lm_evaluation_harness/tasks/putnam_axiom", f"{W}/a10/tasks_post", "post")
shutil.copy(f"{W}/eric_repro_copy/tasks/minerva_utils_jan25.py", f"{W}/a10/tasks_pre/minerva_utils_jan25.py")
print("ok")
