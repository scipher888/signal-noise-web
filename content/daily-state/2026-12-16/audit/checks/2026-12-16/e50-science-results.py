import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-science-results', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'In open-ended science, forty agents posted about four hundred cancer-gene checks in thirty-five hours'}


def check(ctx):
    q = ctx.find('anthropic', r'In 35 hours with about 40 agents at work at once, the team posted about 400 results')
    return ctx.fail('anthropic', q, '400 counts open-ended research results, not cancer-gene checks; the gene work is one agent’s example.') if q else ctx.need('anthropic', None, 'Check what the 400 results count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
