import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-stanford-leadership', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'A Stanford-led benchmark similarly found that when one teammate pushed hard for personal priorities, the AI often sided with them against the group'}


def check(ctx):
    q = ctx.find('mollick', r'A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team')
    if q:
        return ctx.fail('mollick', q, 'The finding matches, but researchers at Stanford and elsewhere does not establish Stanford leadership.')
    return ctx.need('mollick', None, 'Locate the benchmark attribution and finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
