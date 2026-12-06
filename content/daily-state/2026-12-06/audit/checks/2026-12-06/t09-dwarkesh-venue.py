import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-dwarkesh-venue', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI takeoff and treaties', 'quote': 'On the Dwarkesh Podcast'}


def check(ctx):
    return ctx.require('framing', r'framing \(Dwarkesh Podcast\): Podcast transcript of two researchers debating AI timelines')


if __name__ == '__main__':
    run_cli(CLAIM, check)
