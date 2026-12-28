import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-critics-defenders', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini cryptanalysis guardrails', 'quote': 'critics warn complexity math blocks hurt defenders'}


def check(ctx):
    return ctx.require('superalesha2', r'ban computational complexity mathematics', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage', note='An attributed warning, not an established harm.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
