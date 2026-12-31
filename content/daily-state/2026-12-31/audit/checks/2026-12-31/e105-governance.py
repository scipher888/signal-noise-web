import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-governance', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok distillation', 'quote': 'public-company governance breaks down'}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Tesla is a public company with its own shareholders'), 'Governance judgment, not a finding in the source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
