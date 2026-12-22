import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-transparency-race', 'artifact': 'episode', 'type': 'attribution', 'story': 'Research telemetry', 'quote': 'Ramez Naam praised this transparency race with OpenAI'}


def check(ctx):
    return ctx.require('ramez2', r'Really delighted to see the depth of data @AnthropicAI released', r'race to the top on AI transparency.{0,100}OpenAI', note='Naam praises transparency, but the supplied post does not name OpenAI as the other participant.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
