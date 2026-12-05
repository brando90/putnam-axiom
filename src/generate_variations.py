from pathlib import Path
import importlib
import argparse
import json
import random
import numpy as np

from variations.utils import PUTNAM_VARIATIONS
ORIGINAL_DATASET = {}

def load_generators(original_data_dir: Path):
    years = set()

    with open(original_data_dir, 'r') as f:
        data = json.load(f)
        
    for i in range(len(data)):
        
        year_id = data[i]['id']
        year = year_id.split('_')[0]

        ORIGINAL_DATASET[year_id] = data[i]
        if year in years:
            continue
        years.add(year)
        try:
            importlib.import_module(f'variations.putnam{year}')
        except Exception as e:
            if isinstance(e, ImportError):
                print(f'ImportError: No module putnam{year} found.\n{e}')
            else:
                print(f'Error while importing putnam{year}: {e}.\n\nSkipping...')
            continue

        print(f'Loaded generators for Putnam {year}.')


def generate_variations(year, id_, func, save_dir, orig_dir, num_variations=5, seed=42):
    try:
        original = ORIGINAL_DATASET[year + '_' + id_]
    except Exception as e:
        return None, None
    save_dir.mkdir(parents=True, exist_ok=True)
    problems = []

    try:
        for i in range(num_variations):

            # variation_save_dir = save_dir / f'variation_{i + 1}'
            # variation_save_dir.mkdir(parents=True, exist_ok=True)

            # deterministic per (seed, item, snapshot); str seeds use sha512, independent of PYTHONHASHSEED
            variation = func.sample(rng=random.Random(f'{seed}|{year}_{id_}|{i + 1}'), original=original)

            problem = {
                'year': year,
                'id': id_,
                'problem': variation['problem'],
                'solution': variation['solution'],
                'type': variation['type'],
                'answer_type': original['answer_type'],
                'variation': str(i + 1),
                'rename_only': variation['rename_only']
            }
            problems.append(problem)
        
        original_problem = {
            'year': year,
            'id' : id_,
            'problem': original['problem'],
            'solution': original['solution'],
            'answer_type': original['answer_type']
        }
    
    except Exception as e:
        # fail loudly: a silently skipped item would change the benchmark without anyone noticing
        raise RuntimeError(f'Error while generating variation for {year}_{id_}: {e}') from e
    else:
        print(f'Variations generated for {year}_{id_}.')
    
    return problems, original_problem

# def generate_originals(year, id_, func, save_dir):
#     try:
#         orig_save = save_dir / 'original'
#         orig_save.mkdir(parents=True, exist_ok=True)

def generate(args):
    random.seed(args.seed)  # unused by generators now (explicit rng per item); kept for any legacy helper
    np.random.seed(args.seed)

    save_dir = Path(args.save_dir)
    save_dir.mkdir(parents=True, exist_ok=True)

    save_orig_dir = Path(args.save_orig_dir)
    save_orig_dir.mkdir(parents=True, exist_ok=True)

    print('=' * 50)
    print('Loading generators...')
    print('=' * 50)

    original_data_dir = Path(args.original_data_dir)
    load_generators(original_data_dir)

    print('=' * 50)
    print('Generating variations...')
    print('=' * 50)

    vars = []
    original = []
    print("Available years in PUTNAM_VARIATIONS:", PUTNAM_VARIATIONS.keys())
    print(PUTNAM_VARIATIONS['1946'], PUTNAM_VARIATIONS['1947'])

    if args.problem_keys:
        print(f'Generating variations for problems: {args.problem_keys}.\n')
        for year, ids in args.problem_keys.items():
            for id_ in ids:
                func = PUTNAM_VARIATIONS[year][id_]
                generate_variations(year, id_, func, save_dir, save_orig_dir, args.num_variations, args.seed)
    else:

        totCount = 0
        print('Generating variations for all problems.\n')
        # print(PUTNAM_VARIATIONS)
        for year, problems in PUTNAM_VARIATIONS.items():
            for id_, func in problems.items():
                problems, original_problem = generate_variations(year, id_, func, save_dir, save_orig_dir, args.num_variations, args.seed)
                if not problems: continue
                totCount += 1
                vars.extend(problems)
                original.append(original_problem)
    print('TOTAL COUNT:',totCount)
    # release gate: no identical rows ever; near-copies only for rows tagged rename_only (reported as their own split)
    import sys as _sys, os as _os
    _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
    import variation_guard
    _bad = variation_guard.check(vars, original, allow_rename_only=True)
    if _bad and getattr(args, 'allow_near_copies', False):
        _line = f'OVERRIDE generate_variations --allow_near_copies: {len(_bad)} near-copy rows written to {save_dir} (draft only, not a release)\n'
        _sys.stderr.write(_line)
        with open(_os.environ.get('VARIATION_GUARD_LOG', 'variation_guard_overrides.log'), 'a') as _f:
            _f.write(_line)
    elif _bad:
        raise SystemExit(f'variation_guard: {len(_bad)} rows fail, e.g. {_bad[:3]}; nothing written')
    with open(f'{save_dir}/test.json', 'w') as f:
        json.dump(vars, f, indent = 4)
    
    with open(f'{save_dir}/original.json', 'w') as f:
        json.dump(original, f, indent = 4)

    print('=' * 50)
    print(f'Variations generated and saved in {save_dir}.')
    print('=' * 50)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate variations of problems.')
    parser.add_argument('--num_variations', type=int, default=5, help='Number of variations to generate.')

    parser.add_argument('--allow_near_copies', action='store_true', help='write even if variation_guard fails (logged; drafts only)')
    parser.add_argument('--save_dir', type=str, default='putnam-axiom/data/Putnam-AXIOM_Variations_v4',
                        help='Directory to save variations.')
    parser.add_argument('--save_orig_dir', type=str, default='putnam-axiom/data/Putnam-AXIOM_Variations_v4',
                        help='Directory to save original version of variations.')
    parser.add_argument('--original_data_dir', type=str, default='putnam-axiom/data/Putnam_AXIOM_Original_v3.json',
                        help='Original data directory. i.e. directory containing original Putnam problems.')

    parser.add_argument('--seed', type=int, default=42, help='Random seed.')

    parser.add_argument('--problem_keys', type=str, default='{}',
                        help='Keys of problems to generate variations for. Format: \'{"year": ["id1", "id2", ...], '
                             '...}\'. If not provided, all problems will be generated.')

    args = parser.parse_args()
    args.problem_keys = json.loads(args.problem_keys.replace("'", "\""))
    generate(args)
    # print(PUTNAM_VARIATIONS)
    # with open('putnam-axiom/data/Putnam_AXIOM_Original.json', 'r') as file:
    #     data = json.load(file)
    #     print(len(data))
