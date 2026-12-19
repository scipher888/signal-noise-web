import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-helium-pitch', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': 'Google DeepMind launching Gemini Helium to match flagship scores at lower cost'}


def check(ctx):
    return ctx.require('artificialanlys', r'@GoogleDeepMind has released Gemini Helium', r'level with Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task', note='The match is on the Intelligence Index, not across all benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
