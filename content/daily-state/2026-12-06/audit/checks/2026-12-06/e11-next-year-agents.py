import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-next-year-agents', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Self-sustaining agents', 'quote': 'next year could bring agents able to earn revenue, hold crypto assets, and buy their own compute'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'Next year they.ll be able to generate their own revenues, own assets \(probably crypto\), use their profits to buy their own compute', note='This supports a possibility in Suleyman’s forecast; crypto is his proposed likely asset, not a certainty.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
