import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-paper-counterpressures', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': "OpenAI's paper notes counterpressures: delegating decisions confers competitive advantage, OpenAI lacks concrete benchmarks or pause thresholds for understanding gaps, automation erodes how junior researchers build judgment, and specialist comprehension does not ensure democratic governance without industry lockstep"}


def check(ctx):
    q = ctx.find('openai22', r'As more research is automated, how will new researchers gain the experience needed to exercise independent judgment')
    return ctx.fail('openai22', q, 'The essay raises a question about training, not a demonstrated erosion; it also discusses democratic governance and industry lockstep separately.') if q else ctx.need('openai22', None, 'Check which counterpressures the essay asserts and which it poses as questions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
