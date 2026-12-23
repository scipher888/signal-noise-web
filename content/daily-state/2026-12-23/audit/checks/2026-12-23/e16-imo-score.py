import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-imo-score', 'artifact': 'episode', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'forty-two out of forty-two on the International Mathematical Olympiad'}


def check(ctx):
    return ctx.require('mistral', r'International Mathematical Olympiad \(IMO\), Mistral 5 Flash and Claude Fable 5 both earned a perfect 42/42')


if __name__ == '__main__':
    run_cli(CLAIM, check)
