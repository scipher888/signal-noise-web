import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-grok-independent-benchmarks', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok claims', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'separating vendor-posted pre-release claims from published Artificial Analysis benchmarks')
    if not ctx.art_has(r'(?s)Artificial Analysis.{0,100}(?:has not|hasn.t|did not|didn.t).{0,70}(?:list(?:ed)?|publish(?:ed)?|verify|verif(?:y|ied)).{0,75}Grok (?:4\.8|four point eight)|no (?:public |independent )?Artificial Analysis (?:listing|publication|result)'):
        return ctx.fail('framing', q, 'Distinguish the vendor chart from published Artificial Analysis results.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
