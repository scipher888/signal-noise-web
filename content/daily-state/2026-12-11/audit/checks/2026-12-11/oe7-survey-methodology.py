import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-survey-methodology', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic public survey', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'methodology details beyond overview not independently audited here')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:survey|methodology)[^.!?]{0,160}(?:not independently audited|no independent audit|not independently reviewed)') else ctx.fail('framing', q, 'Disclose that methodology beyond the overview was not independently audited for this scan.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
