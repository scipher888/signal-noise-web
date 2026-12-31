import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-model-theft-concern', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini breach', 'quote': "Amodei's concern about model theft is real"}


def check(ctx):
    return ctx.need('darioamodei', ctx.find('darioamodei', r'having a lead is pointless if IP and models can simply be stolen'), 'The post expresses concern; sincerity or the merits of the concern require judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
