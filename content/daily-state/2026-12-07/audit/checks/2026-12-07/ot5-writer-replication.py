import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-writer-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent instruction edits', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not yet peer-reviewed or independently replicated')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)not (?:yet )?independently (?:replicated|reproduced)|no independent replication|not (?:yet )?peer[- ]reviewed or independently replicated|unreplicated') else ctx.fail('framing', q, 'State that the Writer findings have not been independently replicated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
