import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-eight-to-eighteen', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini Helium launch', 'quote': 'rising from 8 to 18 percent'}


def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
