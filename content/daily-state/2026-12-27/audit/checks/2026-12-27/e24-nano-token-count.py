import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-nano-token-count', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia strategy', 'quote': 'Mistral five Nano burned thirty-two thousand seven hundred sixty-seven tokens in one call'}


def check(ctx):
    return ctx.require('nvidia2', r'Mistral 5 Nano.*in one shot over an API call.*burned 32,767 tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
