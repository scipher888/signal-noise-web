import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-permissive-norms', 'artifact': 'episode', 'type': 'comparison', 'story': 'No Claude license', 'quote': "MITNC's company blacklist breaks permissive licensing norms"}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'it firmly forbids any firm or person tied to Anthropic'), 'The exclusion is documented; classifying it against permissive licensing norms requires a standard or legal judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
