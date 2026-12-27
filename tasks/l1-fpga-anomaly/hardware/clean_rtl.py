"""Writes a copy of Verilog sources that meets the text rules of SCORING.md section 7, for example of the output of an HLS tool.

  python -I clean_rtl.py IN_DIR OUT_DIR          needs numpy: run it in the environment of requirements.txt (venv or image)

OUT_DIR (new or empty) becomes the folder core/ of the submission: simulate and build these files and no others. All .v, .sv, .mem and .dat files
of IN_DIR and its subfolders are written into one folder. The logic that synthesis reads is not changed:
- `ifdef and `ifndef blocks: the branch that Vivado synthesis takes. The macro SYNTHESIS is set, and those that the file itself defines; no other;
- `include "file": the text of the file is put in its place;
- regions from "synthesis translate_off" to "synthesis translate_on" are removed;
- statements that only print or stop a simulation ($display, $finish and so on) become "begin end";
- "folder/file.mem" becomes "file.mem"; the file must be there, seen from IN_DIR or from the folder of the source file;
- "/*verilator lint_off" comments with a wrong list of names are removed, because Verilator stops at them;
- a file that breaks a rule and holds no module that l1_core uses is left out, for example a deadlock monitor of Vitis HLS.
Everything else stays byte for byte, also the number of lines unless a file is included. Every change is printed. The program stops with file and line
at anything it cannot decide. Exit code 0: written and checked, 1: stopped, nothing written.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse_reports import FUNCTIONS, SWITCH, SWITCH_KEY, core_fault

TOKEN = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|\\\S+|`[A-Za-z_]\w*|\$[A-Za-z_][\w$]*|[A-Za-z0-9_][\w$]*|\s+|.', re.S)
DEFINE = re.compile(r"`define[ \t]+([A-Za-z_]\w*)(?:[^\\\n]|\\[^\n]|\\\r?\n)*")
PRINTS = re.compile(r"\$(f?(display|write|strobe|monitor)[bho]?|monitor(on|off)|error|warning|info|fatal|finish|stop|fclose|fflush|dump\w*|timeformat|printtimescale)")
INCLUDE = re.compile(r'`include[ \t]+"([^"\n]+)"')
GUARD = re.compile(r"(?:\s|//[^\n]*\n|/\*(?:[^*]|\*(?!/))*\*/|`timescale[^\n]*\n)*`ifndef[ \t]+(\w+)\s+`define[ \t]+(\w+)", re.S)      # include guard of a header
WORDS = re.compile(r"(translate|synthesis)_(off|on)\b", re.I)
HEADERS = (".vh", ".svh", ".h", ".v", ".sv")


class Stop(Exception):
    pass


def blank(text):
    return "\n" * text.count("\n")


class Cleaner:
    def __init__(self, files):
        """files: {path in IN_DIR: text}, text empty for .mem and .dat."""
        self.files, self.notes = files, []
        self.data = {os.path.basename(p) for p in files if p.endswith((".mem", ".dat"))}
        named = {os.path.basename(x) for t in files.values() for x in INCLUDE.findall(t)}
        self.defined = {p: self.defines(p) for p in files if p.endswith((".v", ".sv")) or os.path.basename(p) in named}

    def defines(self, path):
        """Macros that a file defines anywhere, without its include guard."""
        g = GUARD.match(self.files[path])
        return set(re.findall(r"`define[ \t]+(\w+)", self.files[path])) - ({g.group(1)} if g and g.group(1) == g.group(2) else set())

    def hidden_include(self, path, name, doubt, seen=()):
        """Macros of a header that is included where synthesis does not read."""
        found = [p for p in self.files if os.path.basename(p) == os.path.basename(name) and p not in seen]
        if not found and not seen:
            doubt.add("")                  # the header is missing: it could define anything
        for p in found:
            doubt |= self.defines(p)
            for x in INCLUDE.findall(self.files[p]):
                self.hidden_include(p, x, doubt, seen + (p,))

    def note(self, place, text):
        self.notes.append("%s:%d: %s" % (place + (text,)))

    def preprocess(self, path, macros, doubt, chain=()):
        """List of (text, (file, line)): what synthesis reads."""
        text, out, stack, line, pos = self.files[path], [], [], 1, 0          # stack: [kind, branch is read, a branch was read before, line]
        stop = lambda why: Stop("%s:%d: %s" % (path, line, why))
        while pos < len(text):
            d = DEFINE.match(text, pos)
            tok = d.group(0) if d else TOKEN.match(text, pos).group(0)
            start, pos = pos, pos + len(tok)
            place, on, keep = (path, line), all(s[1] for s in stack), True
            hidden = any(s[0] == "translate_off" for s in stack)
            comment = tok[:2] in ("//", "/*")
            word = SWITCH.fullmatch(tok) if comment else None
            if word and not (stack and not on and not hidden):
                if not word.group("key") and not word.group("long"):
                    raise stop("a comment that is only 'on' or 'off' can switch synthesis off in Vivado; reword it")
                if tok.lower().rstrip("*/ \t\r").endswith("off"):
                    if not hidden:
                        stack.append(["translate_off", False, True, line])
                        self.note(place, "region without synthesis removed")
                elif hidden:
                    if stack[-1][0] != "translate_off":
                        raise stop("`ifdef inside a translate_off region does not end in it")
                    stack.pop()
                keep = False
            elif comment and on and re.match(r"(//|/\*)\s*verilator lint_\w+ .*[^\w\s*/]", tok):
                self.note(place, "comment removed that Verilator cannot read: " + tok.strip())
                keep = False
            elif on and (WORDS.search(tok) or comment and SWITCH_KEY.match(tok)):
                raise stop("cannot tell whether synthesis reads this as translate_off or translate_on")
            elif tok in ("`ifdef", "`ifndef", "`elsif"):
                m = re.compile(r"[ \t]+([A-Za-z_]\w*)").match(text, pos)
                if not m:
                    raise stop(tok + " without a name on the same line")
                name = m.group(1)
                pos = m.end()
                tok += m.group(0)
                if on or tok[:6] == "`elsif":
                    other = [p for p, v in self.defined.items() if name in v and p not in (path,) + chain and name not in macros]
                    if "" in doubt and name != "SYNTHESIS" and name not in macros and not (GUARD.match(text) and GUARD.match(text).group(1) == name):
                        raise stop("macro %s could come from a header that is included in a translate_off region and is missing in IN_DIR" % name)
                    if name in doubt or name != "SYNTHESIS" and other and not hidden:
                        raise stop("macro %s is defined in %s; it is not certain that synthesis sees it here" % (name, other[0] if other else "a translate_off region"))
                yes = (name in macros) == (tok[:7] != "`ifndef")
                if tok[:6] == "`elsif":
                    if not stack or stack[-1][0] != "if":
                        raise stop("`elsif without `ifdef")
                    stack[-1][1:3] = [yes and not stack[-1][2], stack[-1][2] or yes]
                else:
                    stack.append(["if", yes, yes, line])
                    if on:
                        self.note(place, "%s resolved" % tok)
                keep = False
            elif tok in ("`else", "`endif"):
                if not stack or stack[-1][0] != "if":
                    raise stop(tok + (" of a block that began before translate_off" if stack else " without `ifdef"))
                if tok == "`endif":
                    stack.pop()
                else:
                    stack[-1][1:3] = [not stack[-1][2], True]
                keep = False
            elif d:
                if hidden:
                    doubt.add(d.group(1))
                elif on:
                    if re.search(r"`(ifdef|ifndef|elsif|else|endif|include)\b", tok):
                        raise stop("directive inside a macro")
                    macros.add(d.group(1))
            elif tok == "`undef" and on:
                m = re.compile(r"[ \t]+(\w+)").match(text, pos)
                macros.discard(m.group(1) if m else "")
            elif tok == "`undefineall" and on:
                macros.clear()
            elif tok == "`include" and hidden:
                m = INCLUDE.match(text, start)
                if m:
                    self.hidden_include(path, m.group(1), doubt)
            elif tok == "`include" and on:
                m = re.compile(r'[ \t]+"([^"\n]+)"').match(text, pos)
                want = os.path.normpath(os.path.join(os.path.dirname(path), m.group(1))) if m else None
                found = [want] if want in self.files else [p for p in self.files if m and os.path.basename(p) == os.path.basename(m.group(1))]
                if len(found) != 1:
                    raise stop("`include: %s" % ("found more than once" if found else "file not found in IN_DIR"))
                if found[0] in (path,) + chain:
                    raise stop("`include of a file in itself")
                pos = m.end()
                self.note(place, "`include of %s replaced by its text" % found[0])
                out += self.preprocess(found[0], macros, doubt, (path,) + chain)
                keep = False
            if keep and on:
                out.append((tok, place))
            elif tok.isspace() or "\n" in tok:
                out.append((blank(tok), place))
            line += text.count("\n", start, pos)
        if stack:
            line = stack[-1][3]
            raise stop("%s without an end" % ("`ifdef" if stack[-1][0] == "if" else "translate_off"))
        return out

    def statements(self, part):
        """Removes statements that only print or stop; corrects paths of data files."""
        i, out = 0, []
        solid = lambda k: next((j for j in range(k, len(part)) if part[j][0].strip() and part[j][0][:2] not in ("//", "/*")), len(part))
        while i < len(part):
            tok, place = part[i]
            stop = lambda why: Stop("%s:%d: %s" % (place + (why,)))
            if tok[0:1] == "$" and PRINTS.fullmatch(tok):
                j = solid(i + 1)
                if j < len(part) and part[j][0] == "(":
                    depth = 1
                    while depth and j + 1 < len(part):
                        j += 1
                        depth += {"(": 1, ")": -1}.get(part[j][0], 0)
                    j = solid(j + 1)
                before = next((t for t, _ in reversed(out) if t.strip() and t[:2] not in ("//", "/*")), "")
                if j >= len(part) or part[j][0] != ";" or before in ("=", "(", ",", "?"):
                    raise stop("%s is not a statement of its own" % tok)
                lines = "".join(blank(t) for t, _ in part[i:j])
                out.append(("begin end" + lines + " " * bool(not lines and j + 1 < len(part) and re.match(r"[\w$]", part[j + 1][0])), place))
                self.note(place, tok + " removed")
                i = j + 1
                continue
            if tok[0:1] == "$" and re.match(r"\$[A-Za-z_]", tok) and tok[1:] not in FUNCTIONS:
                raise stop("%s: simulation only, or not known to this program; put it between `ifndef SYNTHESIS and `endif" % tok)
            if tok[0:1] == '"' and tok.endswith(('.mem"', '.dat"')):
                name = re.split(r"[/\\]", tok[1:-1])[-1]
                if tok[1:-1] not in (name, "./" + name):
                    if not {os.path.normpath(tok[1:-1]), os.path.normpath(os.path.join(os.path.dirname(place[0]), tok[1:-1]))} & set(self.files):
                        raise stop("no file %s in IN_DIR%s" % (tok[1:-1], "; a file of the same name in another folder is not taken" if name in self.data else ""))
                    self.note(place, "%s becomes \"%s\"" % (tok, name))
                    tok = '"%s"' % name
            if DEFINE.match(tok) and re.search(r"(?<![\w$])\$(?!(%s)\b)[A-Za-z_]" % "|".join(FUNCTIONS), tok):
                raise stop("system task inside a macro")
            out.append((tok, place))
            i += 1
        return "".join(t for t, _ in out)

    def run(self):
        done, failed, kept, modules = {}, {}, {}, {}
        included = set()
        for p in sorted(self.files):
            name = os.path.basename(p)
            if p.endswith((".mem", ".dat")):
                continue
            if p.endswith((".v", ".sv")):
                try:
                    before = len(self.notes)
                    done[p] = self.statements(self.preprocess(p, {"SYNTHESIS"}, set()))
                    fault = core_fault({**{q: "" for q in self.data}, name: done[p]}, single=True)
                    if fault:
                        raise Stop(fault)
                except Stop as e:
                    failed[p] = str(e)
                    del self.notes[before:]
        # modules that l1_core uses, directly or not; a name counts wherever it occurs as a word
        code = {p: re.sub(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"', " ", done.get(p, self.files[p]), flags=re.S) for p in list(done) + list(failed)}
        has = {p: set(re.findall(r"(?<![\w$])(?:macro)?module\s+(?:automatic\s+|static\s+)?\\?([\w$]+)", t)) for p, t in code.items()}
        words = {p: set(re.findall(r"[\w$]+", t)) for p, t in code.items()}
        use = {p for p in code if "l1_core" in has[p] or not has[p]}
        while True:
            more = {q for q in code if q not in use and any(has[q] & words[p] for p in use)}
            if not more:
                break
            use |= more
        for p, why in failed.items():
            if p in use:
                raise Stop(why)
            for name in sorted(self.defined.get(p, ())):
                user = [q for q in sorted(use) if re.search(r"`%s\b" % name, code[q])]
                if user:
                    line = self.files[p].count("\n", 0, re.search(r"`define[ \t]+%s\b" % name, self.files[p]).start()) + 1
                    raise Stop("%s:%d: defines macro %s, which %s uses, but the file cannot be kept (%s)" % (p, line, name, user[0], why))
            self.notes.append("%s left out: l1_core does not use it (%s)" % (p, why))
        for p in list(done) + [q for q in self.files if q.endswith((".mem", ".dat"))]:
            if p in failed:
                continue
            name = os.path.basename(p)
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
                raise Stop("%s: file names may have letters, digits, points, '_' and '-' only" % p)
            if name in kept:
                raise Stop("two files are named " + name)
            kept[name] = p
        for p in self.files:
            m = re.search(r"create_ip\b.*-module_name\s+(\S+)", self.files[p]) if p.endswith(".tcl") else None
            if m and any(m.group(1) in words[q] for q in use):
                raise Stop("%s: %s is an IP core of Vivado; the package cannot simulate or build it" % (p, m.group(1)))
        fault = core_fault({n: done.get(p, "") for n, p in kept.items()})
        if fault:
            raise Stop(fault)
        return kept, done


def main(source, target):
    files, raw = {}, {}
    if not os.path.isdir(source):
        sys.exit("no folder " + source)
    if os.path.isdir(target) and os.listdir(target) or os.path.realpath(target).startswith(os.path.realpath(source) + os.sep):
        sys.exit("%s must be new or empty, and outside of %s" % (target, source))
    for d, _, names in sorted(os.walk(source)):
        for f in sorted(names):
            p = os.path.normpath(os.path.relpath(os.path.join(d, f), source))
            if f.endswith((".vhd", ".vhdl")):
                sys.exit("%s:1: VHDL; convert it to Verilog first" % p)
            if f.endswith(HEADERS + (".mem", ".dat", ".tcl")):
                with open(os.path.join(d, f), "rb") as h:
                    raw[p] = h.read()
                files[p] = "" if f.endswith((".mem", ".dat")) else raw[p].decode("latin-1")
            else:
                print("%s: not read" % p)
    c = Cleaner(files)
    try:
        kept, done = c.run()
    except Stop as e:
        print("STOPPED, nothing written:", e)
        return 1
    os.makedirs(target, exist_ok=True)
    for name, p in kept.items():
        with open(os.path.join(target, name), "wb") as h:
            h.write(done[p].encode("latin-1") if p in done else raw[p])
    for text in c.notes:
        print(text)
    print("written: %d files, %d of them unchanged; text rules met" % (len(kept), sum(p not in done or done[p].encode("latin-1") == raw[p] for p in kept.values())))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
