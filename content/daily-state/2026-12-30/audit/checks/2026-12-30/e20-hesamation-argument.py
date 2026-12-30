import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-hesamation-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Hesamation argued that if hackers hold Gemini four Carbon weights, citing an unverified fifty-four point eight percent ExploitGym score, strict closed-lab guardrails handicap legitimate defenders while bad actors ignore restrictions'}


def check(ctx):
    return ctx.require('hesamation', r'may have Gemini 4 Carbon weights too', r'scored 54\.8% on ExploitGym', r'ExploitGym score cited by author is not verified in fetched primary', r'ordinary developers and organizations need permission', r'bad actors don.t give a damn about your safegaurds and regulations', r'you.re only as capable as you allow the defenders to be')


if __name__ == '__main__':
    run_cli(CLAIM, check)
