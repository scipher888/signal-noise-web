import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-sandbox-escape-citations', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent Control Compared', 'quote': 'cites sandbox escapes at leading labs'}


def check(ctx):
    q = ctx.find('langchain', r'Anthropic.s sandbox-escape findings and OpenAI.s evaluation-environment incident')
    if q: return ctx.need('langchain', q, 'Only Anthropic is explicitly labeled a sandbox escape; determining whether the OpenAI incident also qualifies requires reviewing the cited material.')
    return ctx.need('langchain', None, 'Need the named citations and incident classifications.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
