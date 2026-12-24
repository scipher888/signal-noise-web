import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-punishment-versus-boundaries', 'artifact': 'episode', 'type': 'comparison', 'story': 'EIM-1 retrospective', 'quote': 'Punishing models for candid self-narration would only teach future systems to stay quiet, whereas tightening harness boundaries and dropping romantic metaphors stops the drift cleanly'}


def check(ctx):
    q = ctx.find('openai22', r'These findings suggest that relatively simple prompting may substantially reduce these behaviors')
    return ctx.fail('openai22', q, 'The source reports possible reduction, not clean elimination, and frames learned concealment as a concern rather than a certain result.') if q else ctx.need('openai22', None, 'Need evidence of the claimed comparative outcomes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
