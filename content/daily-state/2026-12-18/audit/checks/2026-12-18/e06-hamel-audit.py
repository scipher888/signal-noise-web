import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-hamel-audit', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': "Hamel Husain's sweeping audit of flawed AI evaluations"}


def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)', r'Below are examples of issues we found')


if __name__ == '__main__':
    run_cli(CLAIM, check)
