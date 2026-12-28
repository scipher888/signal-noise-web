import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-defender-harm', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'Gemini cryptanalysis guardrails', 'quote': 'complexity math blocks hurt defenders'}


def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage'), 'The source reports a warning rather than measuring harm.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
