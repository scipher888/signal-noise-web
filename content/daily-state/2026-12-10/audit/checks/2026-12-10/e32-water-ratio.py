import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-water-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Indirect water', 'quote': 'That indirect footprint is over four hundred fifty times larger than the sesame-seed drop at the data center itself'}


def check(ctx):
    direct = ctx.find('openai', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')
    indirect = ctx.find('openai', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')
    if not direct or not indirect:
        return ctx.need('openai', indirect or direct, 'Both reported medians are required.')
    return ctx.ok('openai', indirect, '0.91 divided by 0.002 is 455 using the reported rounded figures. Direct-water source: ' + direct)


if __name__ == '__main__':
    run_cli(CLAIM, check)
