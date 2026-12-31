import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-regulatory-moat', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini breach', 'quote': 'looks far more like regulatory moat-building than neutral defense'}


def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'only labs which can comply with federal security standards'), 'Interpretation of policy motives and effects.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
