import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-chase-lock-in', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'LangChain chief executive Harrison Chase warned against single-provider SDK lock-in'}


def check(ctx):
    return ctx.require('hwchase17', r'LangChain CEO \(Harrison Chase\)', r'Getting locked in to a single model provider', r'Building with a provider sdk.*fastest way to get locked in')


if __name__ == '__main__':
    run_cli(CLAIM, check)
