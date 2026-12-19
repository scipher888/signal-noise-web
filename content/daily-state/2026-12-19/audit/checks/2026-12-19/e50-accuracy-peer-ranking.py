import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-accuracy-peer-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': 'accuracy rose six points to fifty-six percent and stayed below Opus 5.5 and GPT-6.2 Sol'}


def check(ctx):
    q = ctx.find('artificialanlys', r'6 point gain in accuracy \(56% vs 50%\)')
    return ctx.need('artificialanlys', q, 'The gain is supported; the cited Opus and Sol percentages are hallucination rates, not accuracy rates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
