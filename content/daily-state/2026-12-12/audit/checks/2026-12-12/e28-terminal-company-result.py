import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-terminal-company-result', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra benchmarks', 'quote': 'OpenAI also reports Astra beating Fable on Terminal-Bench 4.1 at roughly one-tenth the cost'}


def check(ctx):
    return ctx.require('gpt', r'On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2, at one-tenth of Fable’s cost per task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
