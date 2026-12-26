import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-frontier-verification', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'unverified and absent from the model card'}


def check(ctx):
    q = ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified')
    s = ctx.find('ling', r'Claude Opus 5\.5 Max|Gemini 4 Neon Max|GPT-6\.2 Sol Max')
    if s:
        return ctx.need('ling', s, 'Inspect the model reference to see whether it makes the claimed comparison.')
    return ctx.ok('0x0sojalsec', q, 'None of the three named configurations appears in the model-card snapshot.') if q else ctx.need('0x0sojalsec', None, 'Verification status missing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
