import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-sec-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini Titanium launch', 'quote': 'ninety-two point two percent pass at one on SEC-bench Pro'}


def check(ctx):
    return ctx.require('gemini', r'On SEC-bench Pro, Titanium.*92\.2% pass@1 score')


if __name__ == '__main__':
    run_cli(CLAIM, check)
