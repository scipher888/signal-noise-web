import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-surge-win-rates', 'artifact': 'episode', 'type': 'comparison', 'story': 'NemoChonks', 'quote': 'Flash won sixty-eight percent against Kimi K3.1 Pro and sixty-four percent against DeepSeek V4.1 Flash in Surge AI blind coding tests, yet only twenty-eight percent against Claude Opus 5.5'}


def check(ctx):
    return ctx.require('mistral', r'third-party evaluations conducted by Surge AI, it achieved win rates of 68% against Kimi K3\.1 and 64% against DeepSeek-Flash-4\.1-1214', r'Kimi K3\.1 ProDeepSeek V4\.1 Flash 1214Claude Opus 5\.550%68%32%64%36%28%72%', r'Surge AI Blind Win Rate', r'Surge AI agentic coding evaluation', note='The chart gives 28% for Flash versus Opus and identifies the DeepSeek 1214 variant.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
