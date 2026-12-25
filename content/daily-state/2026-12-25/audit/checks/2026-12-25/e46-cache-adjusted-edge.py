import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-cache-adjusted-edge', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': "equalizing cache assumptions narrowed Neon's cost edge to one point nine times"}


def check(ctx):
    return ctx.require('gemini4', r'Equalizing agentic cache rates narrows the peak-effort cost gap against Opus 5\.5 to roughly 1\.9-fold for Gemini 4 Neon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
