import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-author-trigger', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': "vechen's controls isolate human silence as the trigger"}


def check(ctx):
    return ctx.require('silent', r'Across both controls, the cause is cleanly isolated', r'Discovering that humanity went silent does', note='The experiment author’s interpretation of these controls, not an independently established general result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
