import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-no-corroboration', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'a claim uncorroborated by the repository or AI Weekly'}


def check(ctx):
    return ctx.need('amy787', ctx.find('amy787', r'Unverified third-party allegation on X'), 'The scan labels it unverified; absence of corroboration in two other texts requires editorial review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
