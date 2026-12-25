import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-cost-score-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'DeepMind reports Neon led overall at sixty-seven point zero five percent at two point six times lower estimated API cost than Opus five point five, while Helium matched Opus five point five at six point one times lower cost on provisional pricing'}


def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Neon \(xhigh\)\s+67\.05\s+69\.67', r'On the unweighted macro-average, Neon ranked first', r'Neon achieved a 2\.6-fold lower estimated API cost than Opus 5\.5', r'Helium matched Opus 5\.5’s accuracy at 6\.1-fold lower cost', r'Under provisional pricing, Helium achieved a 6\.1-fold lower cost than Opus 5\.5')


if __name__ == '__main__':
    run_cli(CLAIM, check)
