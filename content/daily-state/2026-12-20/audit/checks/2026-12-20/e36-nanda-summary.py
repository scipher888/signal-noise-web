import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-nanda-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'a secondary X summary said DeepMind researcher Neel Nanda resigned for METR and warned monitors could fail in three to twelve months as models hide reasoning'}


def check(ctx):
    return ctx.require('sumolaidowu', r'DeepMind leader Neel Nanda just resigned to join METR and warned AI models are learning to hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail', r'quotes secondary summary of Nanda')


if __name__ == '__main__':
    run_cli(CLAIM, check)
