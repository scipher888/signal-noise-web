import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-cyber-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'NemoChonks', 'quote': 'both topped the open-weight Cyber Index'}


def check(ctx):
    return ctx.support_or_contradict('artificialanlys', r'Flash.*Nano.*tied for first.*Cyber Index', r'Flash \(max\) scores 65, narrowly ahead of Mistral 5 Nano \(max\) and Kimi K3\.1 Pro \(both 64\)', 'Flash was first; Nano tied for second.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
