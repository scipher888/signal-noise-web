import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-seventh-bridge-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': "asked whether Anthropic researcher Levent Alpoge's absolute shtukas and OpenAI's arithmetic tensor geometry add a seventh bridge through information theory"}


def check(ctx):
    return ctx.require('mtslive', r'Strogatz.*Alpoge.*absolute shtukas.*OpenAI.*arithmetic tensor geometry.*seventh.*information theory')


if __name__ == '__main__':
    run_cli(CLAIM, check)
