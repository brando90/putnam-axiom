"""Construct the blinded second-statement input. Do not send solutions or historical proofs."""
from inventory import *
def prompt():
    parts=['''Independently formalize these 11 math questions in Lean 4.22 Mathlib. Return only one Lean file with import Mathlib, namespaces D02 etc. For each write a good faithful def Spec (candidate : ...) : Prop, instantiate it as def checkGold : Prop := Spec gold and def checkWrong : Prop := Spec wrong. Include actual named theorems accepting or refuting each candidate where manageable. No axioms, placeholders, example, new imports, unsupported tactics or directives. Include uniqueness, exact domain, optimization and completeness; avoid proving a tautology or baking answers into predicates. The stated keys might be false. For broken renaming explain in Lean comments and test a concrete instantiation. For variants express a function, using all the texts for variable bindings. Use short compact definitions, no prose outside Lean. Budget one response, aim for 3500 tokens. Do not rely on external files.''']
    for i,k,rs in pilot():
        if i in dual:
            parts.append('D%02d '%i+json.dumps([(r['problem'],key(r)) for r in rs],ensure_ascii=False))
    return '\n'.join(parts)
if __name__=='__main__':print(prompt())
