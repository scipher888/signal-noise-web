import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-mistral-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'Mistral releasing its open-weight NemoChonk models amid licensing pushback'}


def check(ctx):
    q = ctx.find('framing', r'Mistral AI releases open-weight Mistral 5 Flash and Nano.*amid license debate')
    p = ctx.find('natolambert', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses')
    return ctx.ok('natolambert', p, 'The scan identifies the open-weight release; Lambert supplies the licensing pushback.') if q and p else ctx.need('framing', q, 'Need the release and a specific instance of pushback.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
