"""Phase 60: Verification-First Physical Engineering Deliverable Governor (`lut-adapt-ai` PLE Compiler).

Prevents silent `0.0` timeouts (`status 137` / step-budget exhaustion) on multi-hour physical
engineering tasks by:
  1. Deterministically extracting all required output deliverable paths from task instructions.
  2. Injecting verification-first engineering governance (`AHJ > addendum > RFI > IFC`, SI datum
     normalization, early complete V1 deliverable commit, and atomic swap updates).
  3. Monitoring on-disk deliverable completeness across turns and issuing bounded checkpoint /
     wrap-up directives before hard deadlines or container memory exhaustion.
"""

from __future__ import annotations

from dataclasses import dataclass
import posixpath
import re
import shlex
from typing import List, Optional, Sequence

_DELIV_EXT_RE = r"\.(?:zip|xlsx|dxf|ifc|pdf|docx|md|json|csv|txt)"
_WORKDIR_RE = re.compile(r"working in\s+`?(/[A-Za-z0-9_.\-/]+)`?", re.I)
_EXPLICIT_TO_RE = re.compile(
    rf"(?:write|save|deliver|output|create|place)\b[^`\n]{{0,80}}?(?:to|as|at)\s+`([^`\n]+?{_DELIV_EXT_RE})`",
    re.I,
)
_QUOTED_PATH_RE = re.compile(
    rf"`((?:/[A-Za-z0-9_.\-/]+|(?:output|outputs|submission|deliverables?)/[A-Za-z0-9_.\-/]+){_DELIV_EXT_RE})`"
)
_BARE_OUTPUT_RE = re.compile(
    rf"(?<![A-Za-z0-9_.\-/])((?:/filesystem/[A-Za-z0-9_.\-/]+|(?:output|submission)/[A-Za-z0-9_.\-/]+){_DELIV_EXT_RE})\b"
)


def extract_deliverable_paths(instruction: str, workdir: str = "/filesystem") -> List[str]:
    """Extract ordered, deduplicated absolute deliverable file paths from a PLE task instruction."""
    if not instruction:
        return []

    base_dir = workdir.rstrip("/") or "/filesystem"
    m_wd = _WORKDIR_RE.search(instruction)
    if m_wd:
        cand_wd = m_wd.group(1).rstrip("/")
        if cand_wd.startswith("/"):
            base_dir = cand_wd

    found: List[str] = []
    seen = set()

    def add_candidate(raw_path: str) -> None:
        p = raw_path.strip().rstrip(".,;:")
        if not p or any(ch in p for ch in ("*", "?", "<", ">", "{", "}", " ")):
            return
        if not p.startswith("/"):
            p = posixpath.normpath(posixpath.join(base_dir, p))
        else:
            p = posixpath.normpath(p)
        if p not in seen:
            seen.add(p)
            found.append(p)

    for pat in (_EXPLICIT_TO_RE, _QUOTED_PATH_RE, _BARE_OUTPUT_RE):
        for match in pat.finditer(instruction):
            add_candidate(match.group(1))

    return found


def build_verification_first_system_addon(deliverable_paths: Sequence[str]) -> str:
    """Build concise engineering governance instructions enforcing early complete V1 delivery."""
    if deliverable_paths:
        paths_txt = ", ".join(deliverable_paths[:6])
        target_line = f"Target deliverable path(s): {paths_txt}."
    else:
        target_line = "Identify all required deliverable path(s) in the prompt immediately."

    return (
        "\n\n[VERIFICATION-FIRST ENGINEERING PROTOCOL]\n"
        f"- {target_line}\n"
        "- Authority lattice when documents conflict: AHJ letter > addendum > RFI response > "
        "field directive > IFC > bid > permit > preliminary. Never cite superseded revisions or "
        "other buildings' studies in a constraint register (precision < 0.60 voids the register).\n"
        "- Normalize every quantity to the requested SI/spec unit and datum in code; verify "
        "conservation laws and sign/magnitude conventions with Python checks.\n"
        "- Mandatory V1 checkpoint (<= 28 tool calls): write a complete, parseable V1 package to "
        "every required deliverable path early (partial credit beats 0.0 on timeout).\n"
        "- Atomic C(z)=1 updates: when iterating, write to `<target>.tmp`, self-verify it parses "
        "cleanly, then atomically `mv <target>.tmp <target>` so a valid deliverable is always on disk."
    )


@dataclass
class DeliverableGovernor:
    """Tracks on-disk deliverable creation and injects bounded V1 / wrap-up directives."""

    deliverable_paths: List[str]
    workdir: str = "/filesystem"
    marker_path: str = "/tmp/.ple_task_start"
    v1_step_threshold: int = 24
    v1_time_fraction: float = 0.28
    wrap_up_sec: float = 420.0
    nudge_cooldown_steps: int = 10
    total_budget_sec: Optional[float] = None
    last_nudge_step: int = -100
    wrap_up_sent: bool = False

    def check_shell_command(self) -> Optional[str]:
        """Return a safe read-only shell command reporting `OK:<path>` or `MISSING:<path>`.

        When explicit `deliverable_paths` were extracted from the prompt, checks each file
        with `test -s`. Otherwise falls back to a workspace sentinel checking whether any
        non-cache regular file under `self.workdir` was created/modified since `self.marker_path`.
        """
        if self.deliverable_paths:
            clauses = []
            for p in self.deliverable_paths:
                qp = shlex.quote(p)
                clauses.append(
                    f"if [ -s {qp} ]; then printf 'OK:%s\\n' {qp}; else printf 'MISSING:%s\\n' {qp}; fi"
                )
            return "; ".join(clauses)

        qwd = shlex.quote(self.workdir or "/filesystem")
        qmk = shlex.quote(self.marker_path)
        return (
            f"if [ -e {qmk} ]; then "
            f"if find {qwd} -maxdepth 4 -type f -newer {qmk} -not -path '*/__pycache__/*' -not -name '*.pyc' 2>/dev/null | head -n 1 | grep -q .; "
            f"then printf 'OK:workdir_modified\\n'; else printf 'MISSING:%s/deliverable_file\\n' {qwd}; fi; "
            f"else printf 'OK:no_marker\\n'; fi"
        )

    @staticmethod
    def parse_missing_from_output(shell_output: str) -> List[str]:
        """Parse `MISSING:<path>` lines from `check_shell_command()` stdout."""
        missing: List[str] = []
        for line in shell_output.splitlines():
            line_s = line.strip()
            if line_s.startswith("MISSING:"):
                missing.append(line_s[len("MISSING:") :])
        return missing

    def evaluate_turn(
        self,
        step_idx: int,
        time_left_sec: Optional[float],
        missing_paths: Sequence[str],
    ) -> Optional[str]:
        """Return a governor directive if V1 is overdue or remaining task time is low."""
        missing_list = list(missing_paths)

        if time_left_sec is not None and time_left_sec <= self.wrap_up_sec and not self.wrap_up_sent:
            self.wrap_up_sent = True
            if missing_list:
                return (
                    f"[GOVERNOR URGENT WRAP-UP: {int(time_left_sec)}s left] Missing deliverable(s): "
                    f"{', '.join(missing_list)}. Write/assemble a complete valid package at those "
                    "exact path(s) in your next step, verify it exists, and immediately send your "
                    "final summary with NO further optimization or tool calls."
                )
            return (
                f"[GOVERNOR FINAL WRAP-UP: {int(time_left_sec)}s left] On-disk deliverables verified. "
                "Perform zero extra optimizations; reply NOW without calling any tools with a "
                "concise summary of every delivered file and key verified numbers."
            )

        frac_elapsed = 0.0
        if (
            self.total_budget_sec is not None
            and self.total_budget_sec > 0.0
            and time_left_sec is not None
        ):
            frac_elapsed = max(0.0, 1.0 - float(time_left_sec) / float(self.total_budget_sec))

        overdue = (step_idx >= self.v1_step_threshold) or (frac_elapsed >= self.v1_time_fraction)
        if missing_list and overdue and (step_idx - self.last_nudge_step) >= self.nudge_cooldown_steps:
            self.last_nudge_step = step_idx
            return (
                f"[GOVERNOR V1 CHECKPOINT (step {step_idx})]: Deliverable(s) still missing on disk: "
                f"{', '.join(missing_list)}. Write a complete, parseable V1 deliverable to disk NOW "
                "before doing any further sensitivity runs or refinements."
            )

        return None
