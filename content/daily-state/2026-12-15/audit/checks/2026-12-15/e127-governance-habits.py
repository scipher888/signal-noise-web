import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-governance-habits', 'artifact': 'episode', 'type': 'opinion', 'story': 'Human Understanding', 'quote': 'Renaming an internal team and requiring human sign-offs on safety cases are good governance habits'}


def check(ctx):
    return ctx.need('openai22', ctx.find('openai22', r'we ask workload owners to make the following attestation'), 'The governance judgment is normative; distinguish attestations and review from formal signatures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
