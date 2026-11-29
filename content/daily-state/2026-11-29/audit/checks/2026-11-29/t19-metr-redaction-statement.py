import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-metr-redaction-statement', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR report request', 'quote': 'said Anthropic cut a majority of the most informative evidence'}


def check(ctx):
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative')


if __name__ == '__main__':
    run_cli(CLAIM, check)
