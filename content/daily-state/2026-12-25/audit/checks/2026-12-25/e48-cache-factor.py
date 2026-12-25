import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-cache-factor', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'one point nine times'}


def check(ctx):
    return ctx.require('gemini4', r'Under equalized caching, peak-effort Neon shifted to 53% to 54% of Opus 5\.5’s cost, or roughly 1\.9-fold lower')


if __name__ == '__main__':
    run_cli(CLAIM, check)
