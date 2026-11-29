import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-warning-and-redactions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR report request', 'quote': 'after METR warned of a 1.3 to 3 times AI development speedup risk and said Anthropic cut a majority of the most informative evidence'}


def check(ctx):
    q = ctx.find('uk', r'METR.s report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')
    if not q: return ctx.need('uk', None, 'Check forecast, magnitude and attribution.')
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
