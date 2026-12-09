import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-overnight-dreaming', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent Control Compared', 'quote': 'scheduled dreaming jobs rewrite its memory files overnight'}


def check(ctx):
    q = ctx.find('langchain', r'a nightly schedule can run dreaming over recent traces to keep memory up to date')
    if q: return ctx.fail('langchain', q, 'Nightly dreaming is optional and configurable; the source does not say an agent’s memory files are rewritten overnight by default.')
    return ctx.need('langchain', None, 'Need evidence for actual overnight rewriting, not just the possibility.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
