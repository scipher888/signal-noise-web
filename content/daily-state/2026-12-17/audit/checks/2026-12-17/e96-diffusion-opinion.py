import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-diffusion-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Titanium', 'quote': 'embedding offensive capability into commercial security suites rarely stays locked inside a tiny bunker for long'}


def check(ctx):
    return ctx.need(None, None, 'Generalization about diffusion; no frequency or time horizon is defined.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
