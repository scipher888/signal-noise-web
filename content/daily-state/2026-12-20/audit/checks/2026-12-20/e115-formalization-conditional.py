import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-formalization-conditional', 'artifact': 'episode', 'type': 'qualifier', 'story': 'BSD preprint', 'quote': 'If the formalization covers only supporting pieces while leaving the core argument unverified'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'See the Lean guide for the scope of the formalization'), 'The conditional’s premise is neither confirmed nor contradicted by the README pointer.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
