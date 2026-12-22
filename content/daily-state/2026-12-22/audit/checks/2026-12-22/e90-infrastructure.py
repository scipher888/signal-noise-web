import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-infrastructure', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini commentary', 'quote': 'all four debates show frontier AI crossing from consumer software into industrial and scientific infrastructure, forcing labs to improvise private governance on the fly'}


def check(ctx):
    return ctx.need(None, None, 'Interpretive synthesis of the four stories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
