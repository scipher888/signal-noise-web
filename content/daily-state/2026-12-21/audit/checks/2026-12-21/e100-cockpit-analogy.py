import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-cockpit-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'EIM1 incident', 'quote': 'like an airline cockpit override that trusts one pilot without checking the checklist'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'recognized the safeguard override as privilege escalation'), 'Analogy, not a checkable equivalence in the sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
