import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-bloomberg-filings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'X commentators citing Bloomberg and filings cite roughly five billion dollars last quarter and up to one hundred twenty point five billion dollars through twenty twenty-nine'}


def check(ctx):
    return ctx.require('ric_rtp', r'@Ric_RTP:', r'last quarterly filing shows one unnamed client', r'Bloomberg reported that Customer B is Anthropic', r'Anthropic’s share works out to roughly \$5 billion|Anthropic\x27s share works out to roughly \$5 billion', r'IPO filing says it could pay SpaceX up to \$120\.5 billion through 2029', note='The quarterly amount is an estimate derived by this commentator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
