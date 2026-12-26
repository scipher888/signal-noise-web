import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-native-moe', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'a native multimodal mixture-of-experts model'}


def check(ctx):
    return ctx.require('ling', r'a native multimodal mixture-of-experts model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
