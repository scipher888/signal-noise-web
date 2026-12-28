import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-math-restriction-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Riemann eight K and Qwen', 'quote': 'just as Gemini restricted math'}


def check(ctx):
    if ctx.art_has(r'claiming an Anthropic leak[^\n]*just as Gemini restricted math'):
        return ctx.require('pshs04', r'Many things got censored today \(and google neon got nerfed\)', note='Inside the description of the rumor.')
    return ctx.support_or_contradict('gemini', r'we are restricting mathematics generally', r'alongside broader math and scientific queries', 'An unqualified characterization of the policy overstates its scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
