import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-arena-speed', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': 'forty-three percent faster than Hydrogen'}


def check(ctx):
    return ctx.support_or_contradict('arena', r'Hydrogen.*43% higher throughput', r'Gemini 4 Hydrogen \(xHigh\):.*takes 43% less time \(3\.9 vs\. 6\.8 minutes\)', 'Arena uses faster in its headline, but the underlying figure is 43% less task time, not 43% higher speed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
