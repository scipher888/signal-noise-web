import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-internal-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'BSD preprint', 'quote': 'an unreleased internal model'}


def check(ctx):
    return ctx.require('haleeeemahh', r'OpenAI.s unreleased internal model just dropped an 896-PAGE PROOF', note='Verifies what the post says, not model provenance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
