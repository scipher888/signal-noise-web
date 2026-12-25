import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-november-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI capability index', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Baseline report context from November 2026 detailing task-level agent autonomy metrics and self-reported caveats')
    if not ctx.art_has(r'agent autonomy|research tasks.{0,80}(?:without|no) human help|\b46\s*%'):
        return ctx.need('framing', q, 'The episode cites the November index figure, not the task-level autonomy results.')
    return ctx.ok('framing', q) if ctx.art_has(r'self[- ]report(?:ed|s)?|researchers may have changed which tasks') else ctx.fail('framing', q, 'Carry the self-report or task-selection caveat if citing the November autonomy results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
