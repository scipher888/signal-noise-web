import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot09-ergo-local-measurement', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Offline Ergo demo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'measured locally on consumer hardware')
    if not ctx.art_has(r'(?:ran|running|run)[^.!?]*offline[^.!?]*(?:Costco|consumer|laptop)|(?:measured|tested|benchmarked)[^.!?]*(?:Costco|consumer|laptop)'):
        return ctx.fail('framing', q, 'Tie the reported measurements to the local consumer-hardware demo.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
