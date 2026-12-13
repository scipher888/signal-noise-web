import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-no-proofs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'without releasing the proofs'}


def check(ctx):
    return ctx.require('luminabench', r'an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
