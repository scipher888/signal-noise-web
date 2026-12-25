import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-medical-skepticism', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'the skeptical caveats carry more weight than the headline victory lap'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'Strong benchmark scores do not establish readiness'), 'Editorial weighting of the evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
