"""Static Palomar submission checks; not a proof or Comparator certificate."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def lean_code(s):
    out = []
    i = depth = 0
    string = False
    while i < len(s):
        if depth:
            if s.startswith('/-', i):
                depth += 1
                i += 2
            elif s.startswith('-/', i):
                depth -= 1
                i += 2
            else:
                i += 1
        elif string:
            if s[i] == '\\':
                i += 2
            elif s[i] == '"':
                string = False
                i += 1
            else:
                i += 1
        elif s.startswith('/-', i):
            depth = 1
            i += 2
        elif s.startswith('--', i):
            j = s.find('\n', i)
            i = len(s) if j < 0 else j
        elif s[i] == '"':
            string = True
            i += 1
        else:
            out.append(s[i])
            i += 1
    return ''.join(out)


challenge = (root / 'Challenge.lean').read_text(encoding='utf8')
solution = (root / 'Solution.lean').read_text(encoding='utf8')
config = json.loads((root / 'comparator.json').read_text(encoding='utf8'))
namespace = 'EremenkosConjecture.Palomar.'
subject_dirs = ('TauCeti', 'Schoenflies', 'Runge', 'FunctionTheory',
                'ComplexApproximation', 'ComplexDynamics', 'EremenkosConjecture')
files = [root / 'Challenge.lean', root / 'Solution.lean'] + [
    f for d in subject_dirs for f in (root / d).rglob('*.lean')]
check({f.name for f in root.glob('*.lean')} == {'Challenge.lean', 'Solution.lean'},
      'Only Challenge.lean and Solution.lean may be top-level Lean files')
check(len(challenge.splitlines()) <= 1000 and len(challenge.encode()) <= 102400,
      'Challenge exceeds the Palomar size limit')
imports = re.findall(r'^\s*(?:public\s+)?import\s+(\S+)', lean_code(challenge), re.M)
check(bool(imports) and all(n == 'Mathlib' or n.startswith('Mathlib.') for n in imports),
      'Challenge has a non-Mathlib import')
challenge_names = {namespace + n for n in re.findall(
    r'^theorem\s+(\w+)', lean_code(challenge), re.M)}
check(challenge_names == set(config['theorem_names']), 'Comparator theorem names differ')
defs = {namespace + n for n in re.findall(
    r'^(?:noncomputable\s+)?def\s+(\w+)', lean_code(challenge), re.M)}
defs |= {namespace + n for n in re.findall(
    r'^noncomputable\s+instance\s+(\w+)', lean_code(challenge), re.M)}
check(not config.get('definition_names', []), 'The Challenge has no definition holes')
check(len(re.findall(r'\bsorry\b', lean_code(challenge))) == 3,
      'Challenge must have exactly three theorem placeholders')
check(not re.search(r'\b(sorry|admit|axiom|native_decide|sorryAx)\b|Lean\.ofReduceBool',
                    lean_code(solution)), 'Solution has a forbidden proof token')
for file in files:
    code = lean_code(file.read_text(encoding='utf8'))
    label = file.relative_to(root).as_posix()
    check(re.search(r'^module\b', code, re.M) is not None, label + ': missing module')
    check(len(file.read_text(encoding='utf8').splitlines()) <= 10000,
          label + ': exceeds 10,000 lines')
    check(not re.search(r'^\s*(?:public\s+)?import\s+Challenge\b', code, re.M),
          label + ': imports Challenge')
    if file.name != 'Challenge.lean':
        check(not re.search(r'\b(sorry|admit|axiom|native_decide|sorryAx)\b|Lean\.ofReduceBool',
                            code), label + ': forbidden proof token')
manifest = json.loads((root / 'lake-manifest.json').read_text(encoding='utf8'))
check(all(p.get('type') == 'git' and re.fullmatch(r'[0-9a-f]{40}', p.get('rev', ''))
          for p in manifest['packages']), 'A dependency is not pinned to a Git revision')
check((root / 'lean-toolchain').read_text().strip() == 'leanprover/lean4:v4.35.0-rc2',
      'Unexpected Lean toolchain')
for issue in errors:
    print('ERROR:', issue)
print(f'Checked {len(files)} Lean modules and the three Challenge theorems.')
if __name__ == '__main__':
    sys.exit(bool(errors))
